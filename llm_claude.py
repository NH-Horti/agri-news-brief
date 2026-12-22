"""Claude (Anthropic) transport for the summary and editorial LLM calls.

The pipeline was written against the OpenAI Responses API. Rather than rewrite
every caller, this module accepts a Responses-style request body, sends it to
the Claude Messages API through the official SDK, and returns a Responses-shaped
payload, so the existing parsing, output-limit retry and usage accounting keep
working unchanged.

Provider selection (``provider()``):
  LLM_PROVIDER=anthropic|openai forces one; otherwise Claude is used whenever
  ANTHROPIC_API_KEY is set, and OpenAI when it is not.
"""
from __future__ import annotations

import os
from typing import Any

DEFAULT_CLAUDE_MODEL = "claude-opus-5-5"
FALLBACK_BETA = "server-side-fallback-2026-07-01"
# Thinking is always on for current Claude models and counts against max_tokens,
# so the small OpenAI-era output budgets (1.8k-2.4k) would truncate the JSON.
MIN_MAX_TOKENS = 16000
_EFFORT_MAP = {
    "none": "low",
    "minimal": "low",
    "low": "low",
    "medium": "medium",
    "high": "high",
    "xhigh": "xhigh",
    "max": "max",
}
# Rejected (or unenforced) by Claude structured outputs; callers validate these
# constraints themselves after parsing.
_UNSUPPORTED_SCHEMA_KEYS = frozenset(
    {
        "minimum",
        "maximum",
        "exclusiveMinimum",
        "exclusiveMaximum",
        "multipleOf",
        "minLength",
        "maxLength",
        "maxItems",
        "uniqueItems",
    }
)
# USD per 1M tokens (input, output), list prices as of 2026-11.
_PRICING = {
    "claude-fable-5-2": (8.0, 40.0),
    "claude-opus-5-5": (4.0, 20.0),
    "claude-opus-5": (5.0, 25.0),
    "claude-sonnet-5-5": (2.0, 10.0),
    "claude-sonnet-5": (2.0, 10.0),
    "claude-haiku-5-5": (0.1, 0.5),
}


class ClaudeUnavailableError(RuntimeError):
    """Credits, spend limit or credentials make further calls in this run pointless."""


def api_key() -> str:
    return os.getenv("ANTHROPIC_API_KEY", "").strip()


def provider() -> str:
    forced = os.getenv("LLM_PROVIDER", "").strip().lower()
    if forced in ("anthropic", "claude"):
        return "anthropic"
    if forced == "openai":
        return "openai"
    return "anthropic" if api_key() else "openai"


def is_claude_model(model: object) -> bool:
    return str(model or "").strip().lower().startswith("claude")


def summary_model() -> str:
    return os.getenv("CLAUDE_MODEL", "").strip() or DEFAULT_CLAUDE_MODEL


def editorial_model() -> str:
    return os.getenv("EDITORIAL_CLAUDE_MODEL", "").strip() or summary_model()


def sanitize_schema(schema: Any) -> Any:
    """Drop JSON Schema keywords Claude structured outputs reject or ignore."""
    if isinstance(schema, list):
        return [sanitize_schema(item) for item in schema]
    if not isinstance(schema, dict):
        return schema
    out: dict[str, Any] = {}
    for key, value in schema.items():
        if key in _UNSUPPORTED_SCHEMA_KEYS:
            continue
        if key == "minItems":
            try:
                out[key] = 1 if int(value) >= 1 else 0
            except (TypeError, ValueError):
                pass
            continue
        if key in ("properties", "$defs", "definitions") and isinstance(value, dict):
            out[key] = {name: sanitize_schema(sub) for name, sub in value.items()}
            continue
        out[key] = sanitize_schema(value)
    if out.get("type") == "object" and "properties" in out:
        out["additionalProperties"] = False
    return out


def estimate_cost_usd(model: str, input_tokens: int, cached_tokens: int, cache_write_tokens: int, output_tokens: int) -> float | None:
    name = str(model or "").strip().lower()
    for prefix in sorted(_PRICING, key=len, reverse=True):
        if name.startswith(prefix):
            price_in, price_out = _PRICING[prefix]
            uncached = max(0, input_tokens - cached_tokens - cache_write_tokens)
            return round(
                (
                    uncached * price_in
                    + cached_tokens * price_in * 0.1
                    + cache_write_tokens * price_in * 1.25
                    + output_tokens * price_out
                )
                / 1_000_000,
                6,
            )
    return None


def _split_input(request_body: dict[str, Any]) -> tuple[str, list[dict[str, Any]]]:
    raw_input = request_body.get("input")
    if isinstance(raw_input, str):
        return "", [{"role": "user", "content": raw_input}]
    system_parts: list[str] = []
    messages: list[dict[str, Any]] = []
    for item in raw_input or []:
        if not isinstance(item, dict):
            continue
        content = item.get("content")
        if not isinstance(content, str):
            continue
        if str(item.get("role") or "") in ("system", "developer"):
            system_parts.append(content)
        else:
            messages.append({"role": "user", "content": content})
    return "\n\n".join(system_parts), messages


def _tokens(value: Any) -> int:
    try:
        return max(0, int(value or 0))
    except (TypeError, ValueError):
        return 0


def _is_unavailable(exc: Exception) -> bool:
    import anthropic

    if isinstance(exc, (anthropic.AuthenticationError, anthropic.PermissionDeniedError)):
        return True
    if not isinstance(exc, anthropic.APIStatusError):
        return False
    if getattr(exc, "status_code", 0) == 402 or getattr(exc, "type", "") == "billing_error":
        return True
    text = str(getattr(exc, "message", "") or exc).lower()
    return "credit balance" in text or "spend_limit" in text or "spend limit" in text


def responses_compat(
    request_body: dict[str, Any],
    *,
    timeout_sec: float,
    max_retries: int = 0,
    model: str = "",
    client: Any = None,
) -> dict[str, Any]:
    """Run a Responses-style request on Claude and return a Responses-shaped payload."""
    import anthropic

    resolved_model = model if is_claude_model(model) else ""
    if not resolved_model:
        body_model = request_body.get("model")
        resolved_model = str(body_model) if is_claude_model(body_model) else summary_model()

    system, messages = _split_input(request_body)
    kwargs: dict[str, Any] = {
        "model": resolved_model,
        "max_tokens": max(_tokens(request_body.get("max_output_tokens")), MIN_MAX_TOKENS),
        "messages": messages,
    }
    if system:
        kwargs["system"] = system
    output_config: dict[str, Any] = {}
    reasoning = request_body.get("reasoning")
    effort = str(reasoning.get("effort") or "").strip().lower() if isinstance(reasoning, dict) else ""
    effort = os.getenv("CLAUDE_EFFORT", "").strip().lower() or effort
    if effort in _EFFORT_MAP:
        output_config["effort"] = _EFFORT_MAP[effort]
    text_options = request_body.get("text")
    fmt = text_options.get("format") if isinstance(text_options, dict) else None
    if isinstance(fmt, dict) and isinstance(fmt.get("schema"), dict):
        output_config["format"] = {"type": "json_schema", "schema": sanitize_schema(fmt["schema"])}
    if output_config:
        kwargs["output_config"] = output_config

    if client is None:
        client = anthropic.Anthropic(api_key=api_key() or None)
    scoped = client.with_options(timeout=float(timeout_sec), max_retries=max(0, int(max_retries)))
    try:
        try:
            # A safety-classifier decline is re-run server-side on Anthropic's
            # recommended fallback model instead of failing the briefing.
            message = scoped.beta.messages.create(betas=[FALLBACK_BETA], fallbacks="default", **kwargs)
        except anthropic.BadRequestError as exc:
            if "fallback" not in str(exc).lower():
                raise
            message = scoped.messages.create(**kwargs)
    except Exception as exc:
        if _is_unavailable(exc):
            raise ClaudeUnavailableError(str(exc)) from exc
        raise

    stop_reason = str(getattr(message, "stop_reason", "") or "")
    if stop_reason == "refusal":
        details = getattr(message, "stop_details", None)
        raise RuntimeError(f"Claude declined the request ({getattr(details, 'category', None) or 'refusal'}).")
    text = ""
    for block in getattr(message, "content", None) or []:
        if getattr(block, "type", "") == "text":
            text = str(getattr(block, "text", "") or "")
            break

    usage = getattr(message, "usage", None)
    cached = _tokens(getattr(usage, "cache_read_input_tokens", 0))
    cache_write = _tokens(getattr(usage, "cache_creation_input_tokens", 0))
    input_tokens = _tokens(getattr(usage, "input_tokens", 0)) + cached + cache_write
    output_tokens = _tokens(getattr(usage, "output_tokens", 0))
    payload: dict[str, Any] = {
        "id": str(getattr(message, "id", "") or ""),
        "provider": "anthropic",
        "model": str(getattr(message, "model", "") or resolved_model),
        "status": "incomplete" if stop_reason == "max_tokens" else "completed",
        "output": [{"type": "message", "content": [{"type": "output_text", "text": text}]}],
        "usage": {
            "input_tokens": input_tokens,
            "input_tokens_details": {"cached_tokens": cached, "cache_write_tokens": cache_write},
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens,
        },
    }
    if stop_reason == "max_tokens":
        payload["incomplete_details"] = {"reason": "max_output_tokens"}
    return payload


class _CompatResponse:
    status_code = 200
    ok = True
    headers: dict[str, str] = {}

    def __init__(self, payload: dict[str, Any]) -> None:
        self._payload = payload

    def json(self) -> dict[str, Any]:
        return self._payload

    def raise_for_status(self) -> None:
        return None


class ResponsesCompatSession:
    """Stands in for requests.Session where callers POST a Responses request."""

    def __init__(self, *, model: str = "", max_retries: int = 0, client: Any = None) -> None:
        self._model = model
        self._max_retries = max_retries
        self._client = client

    def post(self, url: str, *, headers: Any = None, json: Any = None, timeout: Any = None, **_: Any) -> _CompatResponse:
        return _CompatResponse(
            responses_compat(
                json or {},
                timeout_sec=float(timeout or 90),
                max_retries=self._max_retries,
                model=self._model,
                client=self._client,
            )
        )
