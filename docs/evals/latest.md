## Daily Eval (2026-12-21)
- Overall: **94.16** (warn)
- Operational: **94.84**
- Reader quality: **94.66** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **94.16** (needs_iteration, editorial_acceptance_gate_failed; editorial=83.8, operational=94.8)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=90.0, retrieval=88.1, section_fit=91.1, core=85.0, commodity=88.0
- Briefing cards: 20 / Commodity cards: 64
- Sections: supply:5/5 raw=392, policy:5/5 raw=141, dist:5/5 raw=117, pest:5/5 raw=40
- Metrics: title_unique=1.00, domain_diversity=0.85, low_tier=0.15, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=3.38, false_positive=0.00, hard_reader_issues=0, weak_core=0.00, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=13, commodity_active_today=17, commodity_active_today_unlinked=4, commodity_coverage=0.39, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.85, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **83.80** (daily target 82, tier=daily_pass, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 83.60; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=84.0, section_fit=80.0, core=86.0, summary=88.0, missed=80.0, noise=84.0
- Summary: Solid weekend brief with strong policy anchors (수급조절위, 이상기상 TF) and good supply price story. Weaknesses: pest misses the vivid Yonhap hail-damage citrus story, dist carries a holiday-closure notice and a provincial program better suited to policy, supply includes a generic local advisory, and citrus/rain themes repeat across supply and pest.
- [moderate] missed_candidate: 곰팡내 진동하는 우박 피해 감귤 농장…무너지는 농심 - Concrete hail damage data (1,600ha, 95% drop, 210원/kg compensation dispute) stronger than the generic RNA pesticide overseas feature.
- [moderate] wrong_section: 전북도, 농산물 수급 조절 사업 5배 확대…농가 소득안정 강화 - Provincial supply-control program is policy/supply, not distribution operations.
- [minor] noise: “채소는 이달 30일 과일은 31일 올 마지막 경매”…구리 도매시장 신정... - Single-market holiday schedule notice; low reader value.
- [moderate] noise: 진천군, 잦은 겨울비 대비 월동작물 관리 당부 - Generic county advisory with no market or volume signal; overlaps pest-section rain theme.
- [minor] duplicate_theme: 잦은 비에 감귤 상품성 관리 비상 - Overlaps supply card on 감귤 부피과 from rain; citrus-rain theme repeated.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
