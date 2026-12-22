## Daily Eval (2026-12-22)
- Overall: **93.25** (warn)
- Operational: **97.75**
- Reader quality: **97.57** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **93.25** (needs_major_iteration, editorial_major_issue; editorial=74.7, operational=97.8)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=93.1, section_fit=100.0, core=82.9, commodity=92.0
- Briefing cards: 20 / Commodity cards: 30
- Sections: supply:5/5 raw=247, policy:5/5 raw=105, dist:5/5 raw=68, pest:5/5 raw=33
- Metrics: title_unique=1.00, domain_diversity=0.70, low_tier=0.10, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=3.88, false_positive=0.00, hard_reader_issues=0, weak_core=0.00, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=9, commodity_active_today=13, commodity_active_today_unlinked=4, commodity_coverage=0.27, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.67, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **74.70** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 76.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=2, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=72.0, section_fit=75.0, core=72.0, summary=85.0, missed=70.0, noise=78.0
- Summary: All sections are filled to 5, but the selection has clear editorial defects. Supply carries the same Jeju non-standard washed-radish enforcement story twice, with one copy marked core. Policy omits Chungbuk's 6.2 billion won supply-management package, which sits in the raw pool, while a single cooperative's agrivoltaics item is marked core. Dist relies on award-ceremony stories and also misses Chungbuk. Pest is acceptable but leans heavily on Jeju hail and winter-rain damage, with several overlapping stories.
- [major] duplicate_story: 제주시, 월동무 비규격품 유통 단속…최대 500만원 과태료 - Same Jeju radish enforcement story as position 2.
- [moderate] weak_core: 제주시, 비규격 세척무 유통 지도·단속 추진 - Local enforcement notice is too weak to anchor supply as core.
- [major] missed_candidate: 충북도, 농산물 수급관리에 62억원 투입 - Provincial supply-management expansion with budget and an 8-item scope sits in the raw pool, and it pairs naturally with the selected Jeonbuk story.
- [moderate] weak_core: 강화남부농협, 영농형 태양광으로 소득기반 모색 - Single-cooperative pilot project, not a policy-level core story.
- [moderate] promotional_filler: 청도군, ‘2026년 경북형 공동영농 확산 평가’ 우수상 수상 - Award filler with very low fit (0.38) and only weak distribution relevance.

### Improvement Hints
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
