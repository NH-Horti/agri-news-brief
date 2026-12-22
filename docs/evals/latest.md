## Daily Eval (2026-12-18)
- Overall: **98.01** (warn)
- Operational: **98.51**
- Reader quality: **98.51** (clear; penalty=0.0, cap=100.0, reasons=clear)
- Quality gate: **98.01** (needs_iteration, editorial_acceptance_gate_failed; editorial=81.0, operational=98.5)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=90.0, section_fit=100.0, core=96.2, commodity=91.4
- Briefing cards: 20 / Commodity cards: 45
- Sections: supply:5/5 raw=297, policy:5/5 raw=99, dist:5/5 raw=99, pest:5/5 raw=54
- Metrics: title_unique=1.00, domain_diversity=0.90, low_tier=0.15, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=3.52, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=0.0, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=0.82, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.64, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **81.00** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 81.50; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=editorial_score_min, critical_components_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=80.0, section_fit=82.0, core=78.0, summary=88.0, missed=76.0, noise=85.0
- Summary: Full 5-card sections, but there are weak spots. The policy section has a weak tail of local education and council items plus a 전농 core pick, while stronger candidates go unused (Newsis winter-disaster response, 화훼 SECA editorial, 농정신문 disaster-compensation piece). The dist section double-covers the online wholesale market and includes Jeju direct-sales filler. The pest section carries a promotional 냉해방지제 product card, and the national ToBRFV compensation guideline sits non-core. The supply core leads with a tier-1 franchise-angle tomato story, ahead of more concrete price data.
- [moderate] promotional_filler: 도프의 '아미65·씨에스타52' 겨울철 냉해방지제로 주목 - Company product promotion; adds no risk or control news.
- [moderate] weak_core: 토마토 갈색주름과실바이러스 보상 기준 마련…4개 유형 표준보상 적용 - A national RDA guideline on a named crop virus outranks the 경남 월동 관리 notice.
- [moderate] weak_core: 국회 구내식당 배추김치 절반이 ‘외국산’…전농 “공공급식부터 우리... - Advocacy statement with low fit (0.76); weaker than the national winter-disaster response policy story.
- [moderate] missed_candidate: 눈·한파 걱정하던 겨울 농사, 비·우박에 몸살…재해 대응도 바뀐다 - Concrete national shift in winter disaster response is left out, while local filler is selected.
- [moderate] noise: 한국청과, 농산물 제값 받기 교육 - Local training event; not policy.

### Improvement Hints
- 전반적으로 안정적입니다. 점수 추세가 3일 이상 하락할 때만 임계치 조정이나 query 보강을 수행하면 됩니다.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
