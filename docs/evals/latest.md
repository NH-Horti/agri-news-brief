## Daily Eval (2026-12-22)
- Overall: **95.49** (warn)
- Operational: **96.17**
- Reader quality: **95.99** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **95.49** (needs_iteration, editorial_acceptance_gate_failed; editorial=82.0, operational=96.2)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=85.0, section_fit=97.2, core=77.2, commodity=88.0
- Briefing cards: 20 / Commodity cards: 31
- Sections: supply:5/5 raw=280, policy:5/5 raw=116, dist:5/5 raw=84, pest:5/5 raw=38
- Metrics: title_unique=1.00, domain_diversity=0.70, low_tier=0.05, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=4.10, false_positive=0.00, hard_reader_issues=0, weak_core=0.10, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.82, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **82.05** (daily target 82, tier=daily_pass, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 82.40; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=82.0, section_fit=84.0, core=80.0, summary=85.0, missed=78.0, noise=85.0
- Summary: Usable brief with strong supply/policy anchors (national 수급조절위원회 measures, citrus disaster designation, 가격안정제 debate), but dist leans on award/evaluation stories while the 청송 card has a redundant summary. The pest section misses the stronger 제주 우박·장마 2차 피해 story, and its core includes a small local subsidy. The national 수급조절위원회 story should arguably lead supply.
- [moderate] weak_core: 잦은 비에 시설과채류 병충해 우려…칠곡군, 방제약제 지원 - A small local 20M-won subsidy is weaker than a regional damage escalation story.
- [moderate] missed_candidate: 우박 후폭풍에 가을장마 피해까지…제주 농산물 피해 '일파만파' - Covers concrete secondary damage (한라봉 낙과, 양배추·브로콜리 병해, 부피과 확산), which is stronger than the 거창농협 subsidy.
- [moderate] bad_summary: 경북 청송군, 2026년 경상북도 산지 유통 시책 평가 최우수상 수상 - The summary repeats the same sentence twice and gives no content.
- [moderate] duplicate_theme: 포항시, 7개 농협 손잡고 농산물 판로 넓혔다…경북도 시책평가 우수상 - Two cards cover the same 경북 산지유통 시책평가 award theme.
- [minor] weak_core: 월동무 제값받기 안간힘…제주시, 비규격·톤백 출하 집중단속 - Local enforcement is less weighty than the national 수급 measures.

### Improvement Hints
- 핵심기사 품질 편차가 큽니다. core 기사에는 low-fit·tail 후보를 쓰지 말고, fit 상위권이면서 실제 이슈성이 강한 기사만 남기세요.
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
