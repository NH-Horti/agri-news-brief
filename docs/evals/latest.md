## Daily Eval (2026-12-22)
- Overall: **94.62** (warn)
- Operational: **97.41**
- Reader quality: **97.05** (clear; penalty=0.4, cap=100.0, reasons=clear)
- Quality gate: **94.62** (needs_major_iteration, editorial_major_issue; editorial=77.3, operational=97.4)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=85.0, section_fit=100.0, core=90.6, commodity=89.4
- Briefing cards: 20 / Commodity cards: 31
- Sections: supply:5/5 raw=280, policy:5/5 raw=116, dist:5/5 raw=84, pest:5/5 raw=38
- Metrics: title_unique=1.00, domain_diversity=0.85, low_tier=0.10, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=4.03, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=0.2, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.73, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **77.30** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 78.50; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=76.0, section_fit=80.0, core=78.0, summary=80.0, missed=70.0, noise=82.0
- Summary: All four sections are filled to 5 cards, but the brief misses the day's key national supply story: the 7th 수급조절위원회 decided on extra cabbage stockpiling, winter radish reserves, and early garlic imports. Several tails are weak. Policy carries a council-member speech and a mismatched editorial summary, supply includes a local minimum-price notice as core and a North Korea output item, and the Jeju hail story is split across policy and pest.
- [major] missed_candidate: 정부, 겨울철 배추·무·마늘 수급안정 나서 - This national 수급조절위원회 decision covers cabbage stockpiling, radish reserves, and early garlic imports, and it appears in the raw pools but was not selected.
- [moderate] weak_core: 농산물 가격 하락에도 농가 소득 지킨다…양구군 최저가격 확정 - A county-level minimum-price program is too local to carry a core slot.
- [moderate] bad_summary: [사설]국산 콩·잡곡 판로 대책 시급하다 - The summary talks about cabbage and persimmon emergency supply measures, which does not match the headline's beans and grains topic. The piece is also a low-tier editorial.
- [moderate] noise: 하원호·이영자 밀양시의원 '농정 혁신, 피해 대책' 촉구 - A local council member's speech has low policy value for national readers.
- [minor] duplicate_theme: 제주도, 우박 피해 농가 경영안정 특별 지원대책 추진 - The Jeju hail support story overlaps with the policy TF card that also covers hail support for citrus farmers.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
