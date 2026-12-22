import json
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import editorial_eval
import report_eval


ROOT = Path(__file__).resolve().parents[1]


class _FakeResponse:
    status_code = 200

    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


class _FakeSession:
    def __init__(self):
        self.requests = []

    def post(self, url, headers=None, json=None, timeout=None):
        self.requests.append(
            {
                "url": url,
                "headers": headers or {},
                "json": json or {},
                "timeout": timeout,
            }
        )
        return _FakeResponse(
            {
                "model": "test-model-snapshot",
                "usage": {
                    "input_tokens": 1000,
                    "input_tokens_details": {"cached_tokens": 200},
                    "output_tokens": 100,
                    "total_tokens": 1100,
                },
                "output_text": json_module_dumps(
                    {
                        "score": 91,
                        "scores": {
                            "article_selection": 90,
                            "section_fit": 92,
                            "core_pick_quality": 89,
                            "summary_usefulness": 93,
                            "missed_opportunity": 88,
                            "noise_control": 94,
                        },
                        "summary": "Good briefing with a few visible selection misses.",
                        "issues": [
                            {
                                "type": "missed_better_candidate",
                                "severity": "medium",
                                "section": "supply",
                                "title": "Candidate title",
                                "reason": "A stronger raw candidate was available.",
                                "suggested_action": "Raise recall for the section.",
                            }
                        ],
                        "section_notes": {"supply": "Review top raw pool."},
                        "improvement_suggestions": ["Tighten core selection."],
                    }
                )
            }
        )


class _RateLimitedResponse:
    status_code = 429
    headers = {"Retry-After": "0"}

    def raise_for_status(self):
        raise editorial_eval.requests.HTTPError("429 Too Many Requests")


class _RateLimitedOnceSession(_FakeSession):
    def post(self, url, headers=None, json=None, timeout=None):
        if not self.requests:
            self.requests.append(
                {"url": url, "headers": headers or {}, "json": json or {}, "timeout": timeout}
            )
            return _RateLimitedResponse()
        return super().post(url, headers=headers, json=json, timeout=timeout)


def json_module_dumps(payload):
    return json.dumps(payload)


json_module = json


class EditorialEvalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report_date = "2026-04-10"
        cls.html_text = (ROOT / "docs" / "archive" / f"{cls.report_date}.html").read_text(encoding="utf-8")
        cls.snapshot_payload = report_eval.load_snapshot_payload(
            ROOT / "docs" / "replay" / f"{cls.report_date}.snapshot.json"
        )
        cls.operational_result = report_eval.evaluate_report(cls.report_date, cls.html_text, cls.snapshot_payload)

    def _operational_with_uniform_counts(self, count: int = 5, raw: int = 10) -> dict:
        payload = json.loads(json.dumps(self.operational_result))
        counts = payload.get("counts", {})
        counts["briefing_by_section"] = {section: count for section in report_eval.SECTION_KEYS}
        counts["expected_briefing_by_section"] = {
            section: min(report_eval.PREFERRED_BRIEFING_COUNT_PER_SECTION, raw)
            for section in report_eval.SECTION_KEYS
        }
        counts["raw_by_section"] = {section: raw for section in report_eval.SECTION_KEYS}
        payload["counts"] = counts
        payload["scores"] = {
            **payload.get("scores", {}),
            "commodity_board_quality": 100.0,
        }
        return payload

    def test_build_editorial_payload_includes_selected_and_raw_candidates(self):
        payload = editorial_eval.build_editorial_payload(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            self.operational_result,
            max_raw_per_section=3,
        )

        self.assertEqual(payload["report_date"], self.report_date)
        self.assertEqual(payload["target_score"], 82.0)
        self.assertAlmostEqual(sum(payload["instructions"]["component_weights"].values()), 1.0)
        self.assertGreater(len(payload["selected_briefing_cards"]), 0)
        self.assertEqual(len(payload["raw_candidates_by_section"]["supply"]), 3)
        self.assertIn("source_tier", payload["raw_candidates_by_section"]["supply"][0])
        self.assertIn("source_tier", payload["selected_briefing_cards"][0])
        self.assertIn("operational_eval", payload)
        self.assertIn("section_count_targets", payload)
        self.assertGreater(payload["section_count_targets"]["score"], 0.0)
        self.assertLessEqual(payload["section_count_targets"]["score"], 100.0)

    def test_raw_candidates_show_each_story_once(self):
        # 2026-12-22: 같은 보도자료의 매체판이 후보 상위 10건을 채워 교체안이 중복을 되들였다.
        def row(title, score, tier=2, description=""):
            return {
                "title": title,
                "description": description,
                "link": f"https://example.com/{abs(hash(title))}",
                "score": score,
                "press_tier": tier,
            }

        rows = [
            row("기후변화 인한 농산물 가격 널뛰기 막자…충북도, 62억원 투입해 대응", 44.3, tier=1),
            row("충북도, 내년 농산물 수급관리 62억 투입…채소·과수 지원 4.6배", 43.6, tier=3),
            row("충북도, 농산물값 널뛰기 막는다…수급관리에 62억원 투입", 39.9),
            row("비규격 세척무 유통 지도·단속반 운영", 39.5),
            row("제주시, 비규격 세척무 유통 지도·단속 추진", 39.2),
            row("정부, 겨울철 배추·무·마늘 수급 안정 나서", 39.0),
            row("전북도, 농산물 수급 관리 품목 6개로 확대", 38.0, description="전북도는 94억원을 투입한다."),
        ]
        candidates = editorial_eval._raw_candidates({"raw_by_section": {"supply": rows}}, 3)["supply"]

        titles = [candidate["title"] for candidate in candidates]
        self.assertEqual(len(titles), 3)
        # 같은 사건은 한 건만, 더 높은 매체 등급 판이 자리를 이어받는다.
        self.assertEqual(titles[0], "충북도, 내년 농산물 수급관리 62억 투입…채소·과수 지원 4.6배")
        self.assertEqual(titles[1], "비규격 세척무 유통 지도·단속반 운영")
        self.assertEqual(titles[2], "정부, 겨울철 배추·무·마늘 수급 안정 나서")

    def test_pest_candidates_show_risk_stories_before_awards(self):
        # 2026-12-18: pest 점수 상위는 직원 포상·시상식이었고 한파·병해 기사는 10위 밖이었다.
        def row(title, score):
            return {"title": title, "link": f"https://example.com/{abs(hash(title))}", "score": score}

        rows = [
            row("농진청, 농촌 현안 9건 해결 기여한 직원 18명 특별 포상", 41.9),
            row("연구성과 뒤엔 숨은 주역들…국립농업과학원의 특별한 시상식", 40.1),
            row("경남농기원, 마늘·양파 월동기 생육 관리 당부 한파·서릿발 피해 주의", 31.3),
            row("높은 습도·햇빛 부족 대응, 시설 오이 생육·병해충 점검", 27.0),
            row("따뜻한 겨울에 자두농사 비상…경북농기원, 동계전정·병해충 방제 당부", 15.4),
            row("우박 피해 감귤 사진", 5.0),
        ]
        snapshot = {"raw_by_section": {"pest": rows, "supply": rows}}
        candidates = editorial_eval._raw_candidates(snapshot, 3)

        self.assertEqual(
            [c["title"] for c in candidates["pest"]],
            [
                "경남농기원, 마늘·양파 월동기 생육 관리 당부 한파·서릿발 피해 주의",
                "따뜻한 겨울에 자두농사 비상…경북농기원, 동계전정·병해충 방제 당부",
                "높은 습도·햇빛 부족 대응, 시설 오이 생육·병해충 점검",
            ],
        )
        # 다른 섹션은 점수 순 그대로다.
        self.assertEqual(candidates["supply"][0]["title"], "농진청, 농촌 현안 9건 해결 기여한 직원 18명 특별 포상")

    def test_evaluate_editorial_quality_normalizes_llm_response(self):
        session = _FakeSession()
        result = editorial_eval.evaluate_editorial_quality(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            self._operational_with_uniform_counts(),
            api_key="test-key",
            model="test-model",
            max_raw_per_section=2,
            session_factory=lambda: session,
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["score"], 90.65)
        self.assertEqual(result["model_reported_score"], 91)
        self.assertEqual(result["score_method"], "weighted_components_v1")
        self.assertEqual(result["scores"]["core_pick_quality"], 89)
        self.assertEqual(result["issues"][0]["type"], "missed_candidate")
        self.assertEqual(result["issues"][0]["severity"], "moderate")
        self.assertEqual(result["model"], "test-model")
        self.assertEqual(result["model_snapshot"], "test-model-snapshot")
        self.assertEqual(session.requests[0]["json"]["model"], "test-model")
        self.assertEqual(session.requests[0]["json"]["reasoning"], {"effort": "medium"})
        self.assertEqual(session.requests[0]["json"]["max_output_tokens"], 2400)
        self.assertEqual(session.requests[0]["json"]["text"]["verbosity"], "low")
        self.assertEqual(
            session.requests[0]["json"]["prompt_cache_options"],
            {"mode": "explicit", "ttl": "30m"},
        )
        self.assertEqual(session.requests[0]["json"]["text"]["format"]["type"], "json_schema")
        self.assertIn("raw_candidates_by_section", session.requests[0]["json"]["input"][1]["content"])
        self.assertIn("section_count_targets", session.requests[0]["json"]["input"][1]["content"])
        issue_schema = session.requests[0]["json"]["text"]["format"]["schema"]["properties"]["issues"]["items"]["properties"]
        self.assertEqual(issue_schema["severity"]["enum"], ["blocking", "major", "moderate", "minor"])
        self.assertIn("bad_summary", issue_schema["type"]["enum"])
        self.assertEqual(result["usage"]["input_tokens"], 1000)
        self.assertEqual(result["usage"]["cached_input_tokens"], 200)

    def test_evaluate_editorial_quality_retries_transient_429(self):
        session = _RateLimitedOnceSession()
        with patch.object(editorial_eval.time, "sleep") as sleep_mock:
            result = editorial_eval.evaluate_editorial_quality(
                self.report_date,
                self.html_text,
                self.snapshot_payload,
                self._operational_with_uniform_counts(),
                api_key="test-key",
                model="test-model",
                max_raw_per_section=2,
                session_factory=lambda: session,
            )

        self.assertEqual(result["status"], "success")
        self.assertEqual(len(session.requests), 2)
        sleep_mock.assert_called_once_with(0.0)

    def test_default_model_is_gpt_5_6_sol_and_does_not_follow_generation_model(self):
        session = _FakeSession()
        with patch.dict(os.environ, {"OPENAI_MODEL": "gpt-5.4"}, clear=True):
            result = editorial_eval.evaluate_editorial_quality(
                self.report_date,
                self.html_text,
                self.snapshot_payload,
                self._operational_with_uniform_counts(),
                api_key="test-key",
                max_raw_per_section=2,
                session_factory=lambda: session,
            )

        self.assertEqual(editorial_eval.DEFAULT_EDITORIAL_MODEL, "gpt-5.6-sol")
        self.assertEqual(session.requests[0]["json"]["model"], "gpt-5.6-sol")
        self.assertEqual(result["model"], "gpt-5.6-sol")

    def test_gpt_5_6_sol_usage_estimates_standard_context_cost(self):
        usage = editorial_eval.normalize_openai_usage(
            {
                "usage": {
                    "input_tokens": 1000,
                    "input_tokens_details": {
                        "cached_tokens": 200,
                        "cache_write_tokens": 100,
                    },
                    "output_tokens": 100,
                    "total_tokens": 1100,
                }
            },
            "gpt-5.6-sol",
        )

        self.assertEqual(usage["input_tokens"], 1000)
        self.assertEqual(usage["cache_write_input_tokens"], 100)
        self.assertEqual(usage["estimated_cost_usd"], 0.007225)

    def test_propose_editorial_repair_returns_only_five_raw_links_per_section(self):
        class RepairSession(_FakeSession):
            def post(self, url, headers=None, json=None, timeout=None):
                self.requests.append({"url": url, "headers": headers or {}, "json": json or {}, "timeout": timeout})
                prompt_payload = json_module.loads(json["input"][1]["content"])
                sections = {
                    section: [
                        {"link": row["link"], "is_core": index < 2}
                        for index, row in enumerate(prompt_payload["raw_candidates_by_section"][section][:5])
                    ]
                    for section in report_eval.SECTION_KEYS
                }
                return _FakeResponse(
                    {
                        "model": "gpt-5.6-sol-snapshot",
                        "output_text": json_module_dumps(
                            {"sections": sections, "rationale": "Replaced weak cards."}
                        ),
                    }
                )

        session = RepairSession()
        result = editorial_eval.propose_editorial_repair(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            self._operational_with_uniform_counts(),
            {"status": "success", "score": 70, "issues": []},
            api_key="test-key",
            model="gpt-5.6-sol",
            max_raw_per_section=5,
            session_factory=lambda: session,
        )

        self.assertEqual(result["status"], "success")
        self.assertTrue(all(len(result["sections"][section]) == 5 for section in report_eval.SECTION_KEYS))
        request = session.requests[0]["json"]
        self.assertEqual(request["reasoning"], {"effort": "medium"})
        self.assertEqual(request["max_output_tokens"], 1800)
        self.assertEqual(request["text"]["verbosity"], "low")
        schema = request["text"]["format"]["schema"]["properties"]["sections"]["properties"]
        self.assertTrue(all(schema[section]["minItems"] == 5 for section in report_eval.SECTION_KEYS))

    def test_propose_editorial_repair_excludes_locally_rejected_link(self):
        class RepairSession(_FakeSession):
            def post(self, url, headers=None, json=None, timeout=None):
                self.requests.append({"url": url, "headers": headers or {}, "json": json or {}, "timeout": timeout})
                prompt_payload = json_module.loads(json["input"][1]["content"])
                sections = {
                    section: [
                        {"link": row["link"], "is_core": index < 2}
                        for index, row in enumerate(prompt_payload["raw_candidates_by_section"][section][:5])
                    ]
                    for section in report_eval.SECTION_KEYS
                }
                return _FakeResponse(
                    {
                        "output_text": json_module_dumps(
                            {"sections": sections, "rationale": "Retried without the rejected candidate."}
                        )
                    }
                )

        first_payload = editorial_eval.build_editorial_payload(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            self._operational_with_uniform_counts(),
            max_raw_per_section=6,
        )
        rejected_link = first_payload["raw_candidates_by_section"]["supply"][0]["link"]
        prior_editorial_candidate = first_payload["raw_candidates_by_section"]["policy"][0]
        session = RepairSession()
        result = editorial_eval.propose_editorial_repair(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            self._operational_with_uniform_counts(),
            {"status": "success", "score": 70, "issues": []},
            api_key="test-key",
            max_raw_per_section=6,
            excluded_links_by_section={"supply": {rejected_link}},
            prior_validation_errors=[
                {"section": "supply", "link": rejected_link, "reason": "supply_reader_role_misfit"}
            ],
            prior_editorial_issues=[
                {
                    "type": "wrong_section",
                    "severity": "moderate",
                    "section": "policy",
                    "title": prior_editorial_candidate["title"],
                }
            ],
            session_factory=lambda: session,
        )

        self.assertEqual(result["status"], "success")
        prompt_payload = json_module.loads(session.requests[0]["json"]["input"][1]["content"])
        self.assertNotIn(
            rejected_link,
            [row["link"] for row in prompt_payload["raw_candidates_by_section"]["supply"]],
        )
        self.assertEqual(
            prompt_payload["prior_repair_validation_errors"][0]["reason"],
            "supply_reader_role_misfit",
        )
        self.assertNotIn(
            prior_editorial_candidate["link"],
            [row["link"] for row in prompt_payload["raw_candidates_by_section"]["policy"]],
        )

    def test_repair_constraints_require_missed_and_remove_defective_candidates(self):
        payload = {
            "raw_candidates_by_section": {
                section: [] for section in report_eval.SECTION_KEYS
            },
            "selected_briefing_cards": [],
        }
        payload["raw_candidates_by_section"]["policy"] = [
            {"title": "전국 농업 재해복구비 384억원 확정", "link": "https://example.com/required"},
            {"title": "정부 할인으로 장보기", "link": "https://example.com/excluded"},
            {"title": "시행 주체 없는 AI 가격비교 구상", "link": "https://example.com/noise"},
            {"title": "전국 농업 정책 구조 진단", "link": "https://example.com/non-core"},
            {"title": "지역 기관장 행사 참석", "link": "https://example.com/demote-core"},
        ]
        payload["selected_briefing_cards"] = [
            {
                "section": "policy",
                "title": "전국 농업 정책 구조 진단",
                "is_core": False,
            },
            {
                "section": "policy",
                "title": "지역 기관장 행사 참석",
                "is_core": True,
            },
        ]
        constraints = editorial_eval._repair_editorial_constraints(
            payload,
            {
                "issues": [
                    {"type": "missed_candidate", "severity": "major", "section": "policy", "title": "전국 농업 재해복구비 384억원 확정"},
                    {"type": "promotional_filler", "severity": "moderate", "section": "policy", "title": "정부 할인으로 장보기"},
                    {"type": "noise", "severity": "minor", "section": "policy", "title": "시행 주체 없는 AI 가격비교 구상"},
                    {"type": "weak_core", "severity": "moderate", "section": "policy", "title": "전국 농업 정책 구조 진단"},
                    {"type": "weak_core", "severity": "moderate", "section": "policy", "title": "지역 기관장 행사 참석"},
                ]
            },
        )

        self.assertEqual(constraints["policy"]["required"][0]["link"], "https://example.com/required")
        self.assertEqual(constraints["policy"]["required_core"][0]["link"], "https://example.com/non-core")
        self.assertEqual(constraints["policy"]["non_core"][0]["link"], "https://example.com/demote-core")
        self.assertNotIn(
            "https://example.com/excluded",
            [row["link"] for row in payload["raw_candidates_by_section"]["policy"]],
        )
        self.assertNotIn(
            "https://example.com/noise",
            [row["link"] for row in payload["raw_candidates_by_section"]["policy"]],
        )

    def test_editorial_model_environment_override_has_precedence(self):
        session = _FakeSession()
        with patch.dict(
            os.environ,
            {
                "EDITORIAL_OPENAI_MODEL": "editorial-override",
                "OPENAI_MODEL": "gpt-5.4",
            },
            clear=True,
        ):
            result = editorial_eval.evaluate_editorial_quality(
                self.report_date,
                self.html_text,
                self.snapshot_payload,
                self._operational_with_uniform_counts(),
                api_key="test-key",
                max_raw_per_section=2,
                session_factory=lambda: session,
            )

        self.assertEqual(session.requests[0]["json"]["model"], "editorial-override")
        self.assertEqual(result["model"], "editorial-override")

    def test_section_count_gate_caps_editorial_target_when_underfilled(self):
        class HighScoreSession(_FakeSession):
            def post(self, url, headers=None, json=None, timeout=None):
                self.requests.append({"url": url, "headers": headers or {}, "json": json or {}, "timeout": timeout})
                return _FakeResponse(
                    {
                        "output_text": json_module_dumps(
                            {
                                "score": 99,
                                "scores": {
                                    "article_selection": 99,
                                    "section_fit": 99,
                                    "core_pick_quality": 99,
                                    "summary_usefulness": 99,
                                    "missed_opportunity": 99,
                                    "noise_control": 99,
                                },
                                "summary": "Looks strong.",
                                "issues": [],
                                "section_notes": {"supply": "", "policy": "", "dist": "", "pest": ""},
                                "improvement_suggestions": [],
                            }
                        )
                    }
                )

        underfilled = self._operational_with_uniform_counts(count=5, raw=10)
        counts = json.loads(json.dumps(underfilled["counts"]))
        counts["briefing_by_section"]["dist"] = 2
        counts["expected_briefing_by_section"]["dist"] = 5
        counts["raw_by_section"]["dist"] = 10
        underfilled["counts"] = counts

        result = editorial_eval.evaluate_editorial_quality(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            underfilled,
            api_key="test-key",
            model="test-model",
            session_factory=HighScoreSession,
        )

        self.assertEqual(result["status"], "success")
        self.assertLess(result["score"], 95)
        self.assertNotEqual(result["target_status"], "target_met")
        self.assertFalse(result["acceptance_gate"]["passed"])
        self.assertIn("no_section_underfill", result["acceptance_gate"]["failure_reasons"])
        self.assertEqual(result["section_count_status"], "underfilled")
        self.assertIn("section_count_adjustment", result)

    def test_operational_gate_does_not_overwrite_editorial_score(self):
        class LowButDebatableSession(_FakeSession):
            def post(self, url, headers=None, json=None, timeout=None):
                self.requests.append({"url": url, "headers": headers or {}, "json": json or {}, "timeout": timeout})
                return _FakeResponse(
                    {
                        "output_text": json_module_dumps(
                            {
                                "score": 84,
                                "scores": {
                                    "article_selection": 84,
                                    "section_fit": 86,
                                    "core_pick_quality": 82,
                                    "summary_usefulness": 78,
                                    "missed_opportunity": 80,
                                    "noise_control": 88,
                                },
                                "summary": "Debatable misses, but no deterministic failure.",
                                "issues": [
                                    {
                                        "type": "weak_core",
                                        "severity": "high",
                                        "section": "dist",
                                        "title": "Debatable core",
                                        "reason": "Subjective preference.",
                                        "suggested_action": "Review manually.",
                                    }
                                ],
                                "section_notes": {"dist": "Debatable."},
                                "improvement_suggestions": ["Review edge cases."],
                            }
                        )
                    }
                )

        calibrated_operational = json.loads(json.dumps(self.operational_result))
        calibrated_operational["overall_score"] = 97.9
        calibrated_operational["scores"] = {
            **calibrated_operational.get("scores", {}),
            "section_fit": 100.0,
            "core": 100.0,
            "summary": 100.0,
            "commodity_board_quality": 100.0,
        }
        calibrated_operational["metrics"] = {
            **calibrated_operational.get("metrics", {}),
            "false_positive_rate": 0.0,
            "weak_core_rate": 0.0,
            "editorial_penalty": 0.0,
            "promotional_filler_rate": 0.0,
            "policy_wrong_section_rate": 0.0,
            "dist_weak_ops_rate": 0.0,
            "weak_core_editorial_rate": 0.0,
            "semantic_penalty": 0.0,
        }
        counts = calibrated_operational.get("counts", {})
        counts["briefing_by_section"] = {"supply": 5, "policy": 5, "dist": 5, "pest": 5}
        counts["expected_briefing_by_section"] = {"supply": 5, "policy": 5, "dist": 5, "pest": 5}
        counts["raw_by_section"] = {"supply": 10, "policy": 10, "dist": 10, "pest": 10}
        calibrated_operational["counts"] = counts

        result = editorial_eval.evaluate_editorial_quality(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            calibrated_operational,
            api_key="test-key",
            model="test-model",
            session_factory=LowButDebatableSession,
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["model_reported_score"], 84)
        self.assertEqual(result["score"], 82.8)
        self.assertNotEqual(result["target_status"], "target_met")
        self.assertFalse(result["acceptance_gate"]["passed"])
        self.assertEqual(result["acceptance_gate"]["major_issue_count"], 1)
        self.assertNotIn("score_calibration", result)

    def test_section_count_gate_prefers_five_but_accepts_four_soft_fallback(self):
        operational = self._operational_with_uniform_counts(count=4, raw=10)
        context = editorial_eval._section_count_context(operational)

        self.assertLess(context["score"], 95.0)
        self.assertEqual(context["status"], "soft_fallback")
        self.assertEqual(set(context["soft_fallback_sections"]), set(report_eval.SECTION_KEYS))

        operational = self._operational_with_uniform_counts(count=3, raw=10)
        context = editorial_eval._section_count_context(operational)

        self.assertLess(context["score"], 95.0)
        self.assertEqual(context["status"], "minimum_fallback")

    def test_low_commodity_board_blocks_editorial_acceptance(self):
        class LowButDebatableSession(_FakeSession):
            def post(self, url, headers=None, json=None, timeout=None):
                self.requests.append({"url": url, "headers": headers or {}, "json": json or {}, "timeout": timeout})
                return _FakeResponse(
                    {
                        "output_text": json_module_dumps(
                            {
                                "score": 84,
                                "scores": {
                                    "article_selection": 84,
                                    "section_fit": 86,
                                    "core_pick_quality": 82,
                                    "summary_usefulness": 78,
                                    "missed_opportunity": 80,
                                    "noise_control": 88,
                                },
                                "summary": "Debatable misses, but no deterministic failure.",
                                "issues": [],
                                "section_notes": {"dist": "Debatable."},
                                "improvement_suggestions": ["Review edge cases."],
                            }
                        )
                    }
                )

        operational = self._operational_with_uniform_counts(count=5, raw=10)
        operational["overall_score"] = 97.9
        operational["scores"] = {
            **operational.get("scores", {}),
            "section_fit": 100.0,
            "core": 100.0,
            "summary": 100.0,
            "commodity_board_quality": 82.0,
        }
        operational["metrics"] = {
            **operational.get("metrics", {}),
            "false_positive_rate": 0.0,
            "weak_core_rate": 0.0,
            "editorial_penalty": 0.0,
            "semantic_penalty": 0.0,
        }

        result = editorial_eval.evaluate_editorial_quality(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            operational,
            api_key="test-key",
            model="test-model",
            session_factory=LowButDebatableSession,
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["score"], 82.8)
        self.assertFalse(result["acceptance_gate"]["passed"])
        self.assertIn("commodity_board_score_min", result["acceptance_gate"]["failure_reasons"])
        self.assertNotIn("score_calibration", result)

    def test_clean_high_component_result_passes_editorial_acceptance(self):
        class LowButDebatableSession(_FakeSession):
            def post(self, url, headers=None, json=None, timeout=None):
                self.requests.append({"url": url, "headers": headers or {}, "json": json or {}, "timeout": timeout})
                return _FakeResponse(
                    {
                        "output_text": json_module_dumps(
                            {
                                "score": 88,
                                "scores": {
                                    "article_selection": 88,
                                    "section_fit": 90,
                                    "core_pick_quality": 90,
                                    "summary_usefulness": 92,
                                    "missed_opportunity": 86,
                                    "noise_control": 90,
                                },
                                "summary": "Minor pest-theme overlap only.",
                                "issues": [],
                                "section_notes": {},
                                "improvement_suggestions": [],
                            }
                        )
                    }
                )

        operational = self._operational_with_uniform_counts(count=5, raw=10)
        operational["overall_score"] = 96.2
        operational["operational_score"] = 96.2
        operational["scores"] = {
            **operational.get("scores", {}),
            "section_alignment": 100.0,
            "core_quality": 99.0,
            "summary_quality": 100.0,
            "commodity_board_quality": 96.0,
        }
        operational["metrics"] = {
            **operational.get("metrics", {}),
            "content_false_positive_rate": 0.0,
            "weak_core_rate": 0.0,
            "editorial_quality_penalty": 0.47,
            "promotional_filler_rate": 0.0,
            "policy_wrong_section_rate": 0.0,
            "dist_weak_ops_rate": 0.0,
            "weak_core_editorial_rate": 0.0,
            "semantic_false_positive_penalty": 0.0,
        }

        result = editorial_eval.evaluate_editorial_quality(
            self.report_date,
            self.html_text,
            self.snapshot_payload,
            operational,
            api_key="test-key",
            model="test-model",
            session_factory=LowButDebatableSession,
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["model_reported_score"], 88)
        self.assertEqual(result["score"], 89.2)
        self.assertTrue(result["acceptance_gate"]["passed"])
        self.assertEqual(result["target_status"], "target_met")
        self.assertNotIn("score_calibration", result)

    def test_editorial_improvement_plan_maps_issues_to_shadow_actions(self):
        editorial_result = {
            "status": "success",
            "score": 91,
            "issues": [{"type": "missed_better_candidate"}, {"type": "noisy_article"}],
        }

        plan = editorial_eval.build_editorial_improvement_plan(editorial_result, self.operational_result)

        self.assertTrue(plan["proposal_only"])
        self.assertEqual(plan["mode"], "shadow_replay_loop")
        self.assertEqual(plan["target_status"], "needs_iteration")
        self.assertIn("promotion_gates", plan)
        action_kinds = {action["kind"] for action in plan["recommended_actions"]}
        self.assertIn("candidate_recall", action_kinds)
        self.assertIn("noise_filter", action_kinds)


if __name__ == "__main__":
    unittest.main()
