import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import requests

import editorial_eval
import llm_claude


class _FakeMessages:
    def __init__(self, owner, *, beta):
        self._owner = owner
        self._beta = beta

    def create(self, **kwargs):
        self._owner.calls.append(("beta" if self._beta else "plain", kwargs))
        if self._beta and self._owner.beta_error is not None:
            raise self._owner.beta_error
        return self._owner.message


class _FakeClient:
    def __init__(self, message, beta_error=None):
        self.message = message
        self.beta_error = beta_error
        self.calls = []
        self.options = {}
        self.messages = _FakeMessages(self, beta=False)
        self.beta = SimpleNamespace(messages=_FakeMessages(self, beta=True))

    def with_options(self, **kwargs):
        self.options = kwargs
        return self


def _message(text='{"summaries": []}', stop_reason="end_turn"):
    return SimpleNamespace(
        id="msg_1",
        model="claude-opus-5-5",
        stop_reason=stop_reason,
        stop_details=None,
        content=[SimpleNamespace(type="thinking", thinking=""), SimpleNamespace(type="text", text=text)],
        usage=SimpleNamespace(
            input_tokens=1000,
            output_tokens=200,
            cache_read_input_tokens=0,
            cache_creation_input_tokens=0,
        ),
    )


REQUEST = {
    "model": "gpt-5.6-sol",
    "input": [
        {"role": "system", "content": "SYSTEM"},
        {"role": "user", "content": "USER"},
    ],
    "max_output_tokens": 2400,
    "reasoning": {"effort": "low"},
    "text": {
        "format": {
            "type": "json_schema",
            "name": "x",
            "strict": True,
            "schema": {
                "type": "object",
                "required": ["rows", "score"],
                "properties": {
                    "score": {"type": "number", "minimum": 0, "maximum": 100},
                    "rows": {
                        "type": "array",
                        "minItems": 5,
                        "maxItems": 5,
                        "items": {
                            "type": "object",
                            "required": ["summary"],
                            "properties": {"summary": {"type": "string", "minLength": 85, "maxLength": 140}},
                        },
                    },
                },
            },
        },
        "verbosity": "low",
    },
    "prompt_cache_options": {"mode": "explicit"},
}


class ClaudeTransportTests(unittest.TestCase):
    def test_provider_follows_anthropic_key_unless_forced(self):
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "", "LLM_PROVIDER": ""}):
            self.assertEqual(llm_claude.provider(), "openai")
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "k", "LLM_PROVIDER": ""}):
            self.assertEqual(llm_claude.provider(), "anthropic")
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "k", "LLM_PROVIDER": "openai"}):
            self.assertEqual(llm_claude.provider(), "openai")

    def test_request_is_translated_to_messages_api(self):
        client = _FakeClient(_message())
        with patch.dict(os.environ, {"CLAUDE_MODEL": "", "CLAUDE_EFFORT": ""}):
            payload = llm_claude.responses_compat(REQUEST, timeout_sec=45, max_retries=2, client=client)

        kind, kwargs = client.calls[0]
        self.assertEqual(kind, "beta")
        self.assertEqual(kwargs["fallbacks"], "default")
        self.assertEqual(kwargs["betas"], [llm_claude.FALLBACK_BETA])
        self.assertEqual(kwargs["model"], "claude-opus-5-5")
        self.assertEqual(kwargs["system"], "SYSTEM")
        self.assertEqual(kwargs["messages"], [{"role": "user", "content": "USER"}])
        self.assertEqual(kwargs["max_tokens"], llm_claude.MIN_MAX_TOKENS)
        self.assertEqual(kwargs["output_config"]["effort"], "low")
        self.assertNotIn("thinking", kwargs)
        self.assertNotIn("temperature", kwargs)
        schema = kwargs["output_config"]["format"]["schema"]
        self.assertFalse(schema["additionalProperties"])
        self.assertEqual(schema["properties"]["score"], {"type": "number"})
        rows = schema["properties"]["rows"]
        self.assertEqual(rows["minItems"], 1)
        self.assertNotIn("maxItems", rows)
        self.assertEqual(rows["items"]["properties"]["summary"], {"type": "string"})
        self.assertFalse(rows["items"]["additionalProperties"])
        self.assertEqual(client.options, {"timeout": 45.0, "max_retries": 2})

        self.assertEqual(payload["status"], "completed")
        self.assertEqual(editorial_eval._extract_response_text(payload), '{"summaries": []}')
        usage = editorial_eval.normalize_openai_usage(payload, payload["model"])
        self.assertEqual(usage["input_tokens"], 1000)
        self.assertEqual(usage["output_tokens"], 200)
        self.assertAlmostEqual(usage["estimated_cost_usd"], 0.008)

    def test_truncated_output_is_reported_as_output_limit(self):
        client = _FakeClient(_message(text='{"summ', stop_reason="max_tokens"))
        payload = llm_claude.responses_compat(REQUEST, timeout_sec=45, client=client)
        self.assertTrue(editorial_eval._response_hit_output_limit(payload))

    def test_refusal_raises_instead_of_returning_empty_json(self):
        client = _FakeClient(_message(text="", stop_reason="refusal"))
        with self.assertRaises(RuntimeError):
            llm_claude.responses_compat(REQUEST, timeout_sec=45, client=client)

    def test_fallback_parameter_rejection_retries_plain_request(self):
        import anthropic
        import httpx2

        response = httpx2.Response(400, request=httpx2.Request("POST", "https://api.anthropic.com/v1/messages"))
        error = anthropic.BadRequestError("fallbacks: not supported", response=response, body=None)
        client = _FakeClient(_message(), beta_error=error)
        payload = llm_claude.responses_compat(REQUEST, timeout_sec=45, client=client)
        self.assertEqual([kind for kind, _ in client.calls], ["beta", "plain"])
        self.assertNotIn("fallbacks", client.calls[1][1])
        self.assertEqual(payload["status"], "completed")

    def test_missing_credits_raise_unavailable(self):
        import anthropic
        import httpx2

        response = httpx2.Response(400, request=httpx2.Request("POST", "https://api.anthropic.com/v1/messages"))
        error = anthropic.BadRequestError("Your credit balance is too low", response=response, body=None)
        client = _FakeClient(_message(), beta_error=error)
        with self.assertRaises(llm_claude.ClaudeUnavailableError):
            llm_claude.responses_compat(REQUEST, timeout_sec=45, client=client)


class EditorialRouteTests(unittest.TestCase):
    def test_openai_route_is_untouched_without_anthropic_key(self):
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "", "LLM_PROVIDER": ""}):
            route = editorial_eval._resolve_llm_route("gpt-5.6-sol", "sk", requests.Session)
        self.assertEqual(route, ("gpt-5.6-sol", "sk", requests.Session))

    def test_claude_route_replaces_model_key_and_session(self):
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "ak", "LLM_PROVIDER": "", "EDITORIAL_CLAUDE_MODEL": "", "CLAUDE_MODEL": ""}):
            model, key, factory = editorial_eval._resolve_llm_route("gpt-5.6-sol", "", requests.Session)
            self.assertEqual((model, key), ("claude-opus-5-5", "ak"))
            self.assertIsInstance(factory(), llm_claude.ResponsesCompatSession)

    def test_injected_session_factory_is_never_rerouted(self):
        injected = object()
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "ak", "LLM_PROVIDER": ""}):
            route = editorial_eval._resolve_llm_route("gpt-5.6-sol", "sk", injected)
        self.assertEqual(route, ("gpt-5.6-sol", "sk", injected))



class MainSummaryRouteTests(unittest.TestCase):
    def test_summaries_use_claude_and_stop_after_unavailable(self):
        import main

        payload = {
            "model": "claude-opus-5-5",
            "status": "completed",
            "output": [{"content": [{"type": "output_text", "text": '{"summaries": [{"id": "a", "summary": "요약 문장."}]}'}]}],
            "usage": {"input_tokens": 10, "output_tokens": 5},
        }
        with (
            patch.object(main, "LLM_PROVIDER", "anthropic"),
            patch.object(main, "ANTHROPIC_API_KEY", "ak"),
            patch.object(main, "OPENAI_API_KEY", ""),
            patch.object(main, "_OPENAI_QUOTA_EXHAUSTED", False),
            patch.object(main, "http_session", side_effect=AssertionError("OpenAI must not be called")),
        ):
            with patch.object(llm_claude, "responses_compat", return_value=payload) as call:
                self.assertEqual(main._openai_summarize_rows([{"id": "a"}]), {"a": "요약 문장."})
                self.assertIn("format", call.call_args.args[0]["text"])
            with patch.object(
                llm_claude, "responses_compat", side_effect=llm_claude.ClaudeUnavailableError("credit balance")
            ) as call:
                self.assertEqual(main._openai_summarize_rows([{"id": "a"}]), {})
                self.assertEqual(main._openai_summarize_rows([{"id": "b"}]), {})
                self.assertEqual(call.call_count, 1)


if __name__ == "__main__":
    unittest.main()
