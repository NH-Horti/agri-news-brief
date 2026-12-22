## Daily Eval (2026-12-22)
- Overall: **96.61** (warn)
- Operational: **97.29**
- Reader quality: **97.11** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **96.61** (needs_iteration, editorial_acceptance_gate_failed; editorial=80.2, operational=97.3)
- Scores: completeness=100.0, diversity=96.0, source=80.0, summary=100.0, freshness=100.0, retrieval=93.1, section_fit=100.0, core=89.4, commodity=88.0
- Briefing cards: 20 / Commodity cards: 30
- Sections: supply:5/5 raw=247, policy:5/5 raw=105, dist:5/5 raw=68, pest:5/5 raw=33
- Metrics: title_unique=1.00, domain_diversity=0.90, low_tier=0.20, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=3.60, false_positive=0.00, hard_reader_issues=0, weak_core=0.00, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=9, commodity_active_today=13, commodity_active_today_unlinked=4, commodity_coverage=0.27, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.78, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **80.20** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 80.50; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=0, reasons=editorial_score_min, critical_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=79.0, section_fit=80.0, core=78.0, summary=85.0, missed=78.0, noise=84.0
- Summary: Usable brief with a solid national dist core (distribution cost rate), but the Jeju hail and winter-rain theme is spread across supply, policy and pest. Several picks are local awards or support filler. A national winter-vegetable price-crash story and the Jeju citrus disaster-recognition story were missed, and some core picks are weak.
- [moderate] duplicate_theme: R] 우박·장마에 감귤 산지폐기‥만감류도 '비상' - The Jeju hail and rain theme appears in supply #5, policy #6, dist #14 and pest #16 and #20. That leaves the brief overconcentrated on one story.
- [moderate] missed_candidate: 반도막 난 배춧값…겨울 채소 농가 '울상' - This is a national story on falling winter-vegetable and cabbage wholesale prices. It is stronger supply news than the North Korea crop estimate or the Jeju enforcement item.
- [moderate] weak_core: 올해 북한 식량작물 생산량 485만8000t…가뭄에 전년比 0.9%↓ - North Korean grain output has low relevance to domestic horticulture supply.
- [moderate] weak_core: 농사 돕는 벌과 천적…비용 절감에 해충 방제 까지 - This is a local research and demonstration result, not a current pest risk.
- [moderate] promotional_filler: 청도군, ‘2026년 경북형 공동영농 확산 평가’ 우수상 수상 - This is a local award with a fit score of 0.38 and is only weakly a distribution story.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
