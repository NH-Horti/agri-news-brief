## Daily Eval (2026-12-21)
- Overall: **92.84** (warn)
- Operational: **94.84**
- Reader quality: **94.84** (clear; penalty=0.0, cap=100.0, reasons=clear)
- Quality gate: **92.84** (needs_iteration, editorial_major_issue; editorial=82.6, operational=94.8)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=90.0, retrieval=88.1, section_fit=92.5, core=81.3, commodity=88.0
- Briefing cards: 20 / Commodity cards: 64
- Sections: supply:5/5 raw=392, policy:5/5 raw=141, dist:5/5 raw=117, pest:5/5 raw=40
- Metrics: title_unique=1.00, domain_diversity=0.80, low_tier=0.05, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=3.72, false_positive=0.00, hard_reader_issues=0, weak_core=0.10, editorial_penalty=0.0, commodity_weak=0.00, commodity_items=13, commodity_active_today=17, commodity_active_today_unlinked=4, commodity_coverage=0.39, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.85, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **82.60** (daily target 82, tier=daily_pass, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 82.50; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=no_major_issues, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=82.0, section_fit=80.0, core=82.0, summary=88.0, missed=82.0, noise=82.0
- Summary: All sections are filled 5/5 with mostly relevant stories. However, the 2025 distribution-cost survey appears twice (supply #3 and policy #8). The dist section carries a weak export-award ceremony and a holiday auction schedule. Supply also includes a generic local wintering-crop notice. Policy and pest cores are reasonable.
- [major] duplicate_story: ‘농산물 유통비용률’ 줄었지만…여전히 소비자 가격 절반 수준 - Same 2025 distribution-cost survey as policy #8 (조미채소 유통비 6440원).
- [moderate] wrong_section: ‘제4회 케이푸드플러스 수출탑’ 대상에 삼양식품·남해화학 등 7곳 ‘... - Award ceremony story; it overlaps with the K-food export story in policy and is not a distribution operation.
- [moderate] missed_candidate: "가락시장 경매 채소, 온라인 주문 받아요" - A concrete new wholesale-to-online sales channel is left in the raw pool while filler is selected.
- [minor] noise: 진천군, 잦은 겨울비 대비 월동작물 관리 당부 - Generic local advisory with low fit (0.75); it fits pest better, if anywhere.
- [moderate] weak_core: 마늘·양파 등 조미채소 1만원 중 농가엔 3560원⋯유통비만 6440원 - A survey release is weaker than the two action-oriented policy cores; it should be demoted from core.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
