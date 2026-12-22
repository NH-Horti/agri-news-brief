## Daily Eval (2026-12-18)
- Overall: **97.73** (warn)
- Operational: **98.41**
- Reader quality: **98.23** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **97.73** (needs_iteration, editorial_acceptance_gate_failed; editorial=81.2, operational=98.4)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=90.0, section_fit=100.0, core=96.2, commodity=91.4
- Briefing cards: 20 / Commodity cards: 45
- Sections: supply:5/5 raw=297, policy:5/5 raw=99, dist:5/5 raw=99, pest:5/5 raw=54
- Metrics: title_unique=1.00, domain_diversity=0.80, low_tier=0.15, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=3.63, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=0.82, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.64, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **81.15** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 81.50; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=editorial_score_min, critical_components_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=80.0, section_fit=82.0, core=78.0, summary=85.0, missed=78.0, noise=88.0
- Summary: All sections are filled to 5 cards and most picks are relevant. However, several core picks are weak while stronger candidates went unused. The supply core is a franchise-angle tomato story. The policy core is a 전농 cafeteria complaint, chosen over the national winter-disaster response story (newsis). The dist core is an Asan coop profile, while the strong Seoul Shinmun/Edaily online wholesale stories were unused. The pest section includes a product promo (도프) and a local fire-blight education event. The ToBRFV compensation standard, a national response story, sits only as a tail.
- [moderate] weak_core: 토마토 값 위협하는 바이러스···가격 급락에도 프랜차이즈업계 '노란... - Franchise-angle story with vague substance; the price-polarization story (배추값 40% 하락) is stronger.
- [moderate] weak_core: 국회 구내식당 배추김치 절반이 ‘외국산’…전농 “공공급식부터 우리... - Low-fit (0.76) advocacy piece made core through a repair stage.
- [moderate] missed_candidate: 눈·한파 걱정하던 겨울 농사, 비·우박에 몸살…재해 대응도 바뀐다 - National policy shift on winter-disaster response with high fit (5.32) was left unselected.
- [moderate] weak_core: 아산원예농협, 수출· 수급 안정·신품종 보급 ‘삼박자’ 성장 - Single-coop performance profile is weak as a dist core.
- [moderate] missed_candidate: 겨울채소 수급관리, 계약재배·계약거래에 달렸다 - Tier-1 market-operation story with fit 5.33 was skipped in favor of the Jeju-Namwon 직거래 filler.

### Improvement Hints
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
