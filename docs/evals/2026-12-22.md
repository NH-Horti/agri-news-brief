## Daily Eval (2026-12-22)
- Overall: **93.78** (warn)
- Operational: **95.03**
- Reader quality: **94.28** (capped; penalty=0.8, cap=95.0, reasons=preferred_slot_underfill)
- Quality gate: **93.78** (needs_iteration, editorial_acceptance_gate_failed; editorial=80.8, operational=95.0)
- Scores: completeness=96.4, diversity=98.9, source=100.0, summary=100.0, freshness=100.0, retrieval=85.0, section_fit=100.0, core=82.7, commodity=89.4
- Briefing cards: 19 / Commodity cards: 31
- Sections: supply:4/5 raw=280, policy:5/5 raw=116, dist:5/5 raw=84, pest:5/5 raw=38
- Metrics: title_unique=1.00, domain_diversity=0.68, low_tier=0.05, summary_presence=1.00, summary_numeric=1.00, fresh_72h=1.00, fit_avg=4.49, false_positive=0.00, hard_reader_issues=0, weak_core=0.00, editorial_penalty=0.0, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.73, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **80.80** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 81.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=editorial_score_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=80.0, section_fit=80.0, core=80.0, summary=86.0, missed=78.0, noise=82.0
- Summary: Full 20-card briefing with strong national anchors (수급조절위원회, 유통비용률, 토마토바이러스, 제주 우박). Weaknesses: the supply core is a regional plan while the national 수급조절위 story sits second; supply and policy both carry regional 수급관리 expansion stories (충북/전북); dist carries two near-identical 경북 시책평가 award items; the pest section leans heavily on Jeju hail/damage coverage. The 겨울장마 전국 습해 story and the 배춧값 하락 story were missed.
- [moderate] weak_core: 기후변화 인한 농산물 ‘가격 널뛰기’ 막자…충북도, 62억원 투입해 대... - A regional budget plan holds the lead core slot ahead of the national 수급조절위원회 measures.
- [moderate] duplicate_theme: 전북도, ‘ 농산물 수급관리 품목’ 6개로 확대 - Same regional 수급관리센터 expansion theme as the 충북 card in supply.
- [moderate] duplicate_theme: 포항시, 농산물 통합마케팅 성과…경북 산지유통 평가 우수상 - A second 경북 시책평가 award item; both award cards are near-promotional.
- [minor] promotional_filler: 영천시, 경북도 농산물 산지유통 시책평가 최우수상 수상 - Award PR with little operational news value.
- [moderate] missed_candidate: 때아닌 '겨울 장마'로 전국 농가 습해 직격탄...피해보전 개선 요구 - A nationwide damage story that would add breadth beyond Jeju.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- raw 후보가 충분한데 선호 카드 수(섹션당 5개)에 못 미친 섹션이 있습니다: supply(-1). 빈 5번째 슬롯에는 고품질 수급·유통 cross-fill 후보를 재검토하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
