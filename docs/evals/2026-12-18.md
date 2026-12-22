## Daily Eval (2026-12-18)
- Overall: **98.01** (warn)
- Operational: **98.51**
- Reader quality: **98.51** (clear; penalty=0.0, cap=100.0, reasons=clear)
- Quality gate: **98.01** (needs_iteration, editorial_acceptance_gate_failed; editorial=80.1, operational=98.5)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=90.0, section_fit=100.0, core=96.2, commodity=91.4
- Briefing cards: 20 / Commodity cards: 45
- Sections: supply:5/5 raw=297, policy:5/5 raw=99, dist:5/5 raw=99, pest:5/5 raw=54
- Metrics: title_unique=1.00, domain_diversity=0.90, low_tier=0.15, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=3.52, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=0.0, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=0.82, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.64, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **80.10** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 81.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=editorial_score_min, critical_components_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=80.0, section_fit=82.0, core=78.0, summary=84.0, missed=76.0, noise=82.0
- Summary: All sections are filled to 5, but several picks are weak. The supply core leads with a franchise-angle tomato story while the stronger price-polarization data article sits as non-core. Policy carries weak filler: a wholesaler education event and a county council session. Dist double-covers the online wholesale market. Pest includes a product promotion and duplicates the tomato virus theme. The 겨울채소 계약재배 forum and Seoul's online-wholesale piece were missed, and the Jeju hail/rain disaster story is spread across sections.
- [moderate] weak_core: 토마토 값 위협하는 바이러스···가격 급락에도 프랜차이즈업계 '노란... - Speculative industry-angle piece made core while the concrete national price data piece is non-core.
- [moderate] promotional_filler: 도프의 '아미65·씨에스타52' 겨울철 냉해방지제로 주목 - Commercial product promotion, not a risk or control news item.
- [moderate] promotional_filler: 한국청과, 농산물 제값 받기 교육 - Local education event; it is not policy.
- [minor] noise: [화천군의회 중계석] "농가 생산비 부담 줄이고 귀농귀촌 정착 지원해야... - Local council remarks with low national relevance.
- [moderate] duplicate_theme: 가락시장 직행한 강원도 사과…온라인도매시장 거래액 40% 늘어 - Same online wholesale market 40% growth story as the dist core above it.

### Improvement Hints
- 전반적으로 안정적입니다. 점수 추세가 3일 이상 하락할 때만 임계치 조정이나 query 보강을 수행하면 됩니다.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
