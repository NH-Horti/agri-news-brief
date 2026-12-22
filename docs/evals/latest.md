## Daily Eval (2026-12-18)
- Overall: **97.73** (warn)
- Operational: **98.41**
- Reader quality: **98.23** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **97.73** (needs_iteration, editorial_acceptance_gate_failed; editorial=80.5, operational=98.4)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=90.0, section_fit=100.0, core=96.2, commodity=91.4
- Briefing cards: 20 / Commodity cards: 45
- Sections: supply:5/5 raw=297, policy:5/5 raw=99, dist:5/5 raw=99, pest:5/5 raw=54
- Metrics: title_unique=1.00, domain_diversity=0.80, low_tier=0.15, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=3.48, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=0.82, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.64, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **80.45** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 81.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=editorial_score_min, critical_components_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=80.0, section_fit=80.0, core=78.0, summary=85.0, missed=78.0, noise=84.0
- Summary: Counts met, but the selection has several weaknesses. The Jeju hail/winter-rain story is spread across supply, policy and pest. The supply core is a franchise-angle tomato piece. Dist leans on cooperative-performance and local direct-trade items, while stronger candidates such as the Seoul online-wholesale piece and the contract-trading forum were passed over. Pest includes a product promotion and lacks a stronger national core: the ToBRFV compensation standard sits in a tail slot.
- [moderate] duplicate_theme: 제주도, 겨울 우박·장마 피해 농가 지원 대책 논의 착수 - This duplicates the supply core '재해 인정 제주 월동채소 수급 안정' (same TF meeting).
- [moderate] weak_core: 토마토 값 위협하는 바이러스···가격 급락에도 프랜차이즈업계 '노란... - The franchise-industry angle is speculative; the naeil price-polarization piece has stronger data.
- [moderate] weak_core: 아산원예농협, 수출· 수급 안정·신품종 보급 ‘삼박자’ 성장 - This is a cooperative performance profile, not a timely operational story.
- [moderate] promotional_filler: 도프의 '아미65·씨에스타52' 겨울철 냉해방지제로 주목 - This is a product promotion.
- [moderate] weak_core: 토마토 갈색주름과실바이러스 보상 기준 마련…4개 유형 표준보상 적용 - A national ToBRFV control-compensation standard is stronger than the regional advisory core.

### Improvement Hints
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
