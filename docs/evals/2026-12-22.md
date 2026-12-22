## Daily Eval (2026-12-22)
- Overall: **96.08** (warn)
- Operational: **96.76**
- Reader quality: **96.58** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **96.08** (needs_iteration, editorial_acceptance_gate_failed; editorial=81.1, operational=96.8)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=85.0, section_fit=100.0, core=77.1, commodity=93.3
- Briefing cards: 20 / Commodity cards: 31
- Sections: supply:5/5 raw=280, policy:5/5 raw=116, dist:5/5 raw=84, pest:5/5 raw=38
- Metrics: title_unique=1.00, domain_diversity=0.70, low_tier=0.05, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=3.90, false_positive=0.00, hard_reader_issues=0, weak_core=0.10, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.64, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **81.10** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 81.60; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=editorial_score_min, critical_components_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=80.0, section_fit=76.0, core=78.0, summary=88.0, missed=82.0, noise=86.0
- Summary: Usable brief with strong national items (수급조절위원회, 유통비용률, 감귤 재해인정, 토마토바이러스). Weaknesses: the 수급관리센터 theme is split across supply (전북) and dist (충북); supply cores are local or weak (양구 최저가격 as core); 포항 award filler in supply; and the national 수급조절위원회 story sits in policy rather than supply.
- [moderate] weak_core: 양구군, 농산물 10개 품목 최저가격 결정…농가당 최대 500만원 지원 - A small-county support scheme is a weak supply core.
- [moderate] promotional_filler: 포항시, 7개 농협 손잡고 농산물 판로 넓혔다…경북도 시책평가 우수상 - This is a local award story placed in the wrong section, with negative fit.
- [moderate] wrong_section: 충북도, 농산물 값 널뛰기 막는다…수급관리에 62억원 투입 - It is a supply-management budget story, not distribution, and it duplicates the 전북 수급관리 theme.
- [minor] duplicate_theme: 우박 후폭풍에 가을장마 피해 까지…제주 농산물 피해 ‘일파만파’ - It overlaps with the 제주 hail-support card in policy and the 감귤 재해인정 card in supply.
- [moderate] missed_candidate: 반도막 난 배춧값…겨울 채소 농가 '울상' - It is a concrete price-drop story with wholesale price data, which the supply section lacks.

### Improvement Hints
- 핵심기사 품질 편차가 큽니다. core 기사에는 low-fit·tail 후보를 쓰지 말고, fit 상위권이면서 실제 이슈성이 강한 기사만 남기세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
