## Daily Eval (2026-12-23)
- Overall: **91.32** (warn)
- Operational: **95.32**
- Reader quality: **93.82** (clear; penalty=1.5, cap=100.0, reasons=clear)
- Quality gate: **91.32** (needs_major_iteration, editorial_major_issue; editorial=77.0, operational=95.3)
- Scores: completeness=100.0, diversity=92.0, source=60.0, summary=100.0, freshness=100.0, retrieval=90.6, section_fit=97.2, core=99.2, commodity=88.0
- Briefing cards: 20 / Commodity cards: 30
- Sections: supply:5/5 raw=296, policy:5/5 raw=109, dist:5/5 raw=79, pest:5/5 raw=37
- Metrics: title_unique=1.00, domain_diversity=0.95, low_tier=0.25, summary_presence=1.00, summary_numeric=1.00, fresh_72h=1.00, fit_avg=3.89, false_positive=0.00, hard_reader_issues=0, weak_core=0.00, editorial_penalty=0.0, commodity_weak=0.00, commodity_items=10, commodity_active_today=16, commodity_active_today_unlinked=6, commodity_coverage=0.30, commodity_strict_link=0.90, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.80, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **77.00** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 78.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=76.0, section_fit=78.0, core=72.0, summary=84.0, missed=74.0, noise=82.0
- Summary: Counts met, but the Jeju hail story is spread across policy, dist and pest, and several cores are weak. These include a producer-price story with a thin summary, a Daejeon wholesaler award in policy, and an R&D award as a pest core. Stronger candidates were missed: the Nongmin winter-market slump story, the Garak 20억 support story, and the hail-damaged citrus market-isolation story.
- [major] duplicate_theme: 제주 우박피해 농가 전방위 지원 - Duplicates the pest core on Jeju hail support (63.6억); the hail theme appears across three sections.
- [moderate] weak_core: 농진청, AI 방제 ·돼지 임신진단 등 국가 연구개발 우수성과 100선에 4건... - An R&D award story, not a pest risk; it should not be a core.
- [moderate] weak_core: 생산자물가 0.4% 하락… 애 호박 가격 은 껑충 - The summary is generic and the article itself is thin.
- [moderate] missed_candidate: 이상기상에 울고 값 하락에 울고…겨울농산물시장 '한파' - A national Garak price and volume story covering several winter crops was omitted.
- [moderate] wrong_section: 대전중앙 청과 , 전국 도매시장법인 평가 '1위'…통산 20번째 우수법인 선... - A promotional wholesaler award; it belongs in dist at best.

### Improvement Hints
- 최하위 매체 비중이 높습니다. 섹션당 tier-1 1건, 전체 20% 이하를 목표로 하고 같은 이슈의 tier-2+ 원문으로 교체하세요.
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
