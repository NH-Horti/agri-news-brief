## Daily Eval (2026-12-22)
- Overall: **95.05** (warn)
- Operational: **97.41**
- Reader quality: **97.05** (clear; penalty=0.4, cap=100.0, reasons=clear)
- Quality gate: **95.05** (needs_iteration, editorial_major_issue; editorial=80.1, operational=97.4)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=85.0, section_fit=100.0, core=90.6, commodity=89.4
- Briefing cards: 20 / Commodity cards: 31
- Sections: supply:5/5 raw=280, policy:5/5 raw=116, dist:5/5 raw=84, pest:5/5 raw=38
- Metrics: title_unique=1.00, domain_diversity=0.90, low_tier=0.15, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=4.01, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=0.2, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.73, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **80.10** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 80.60; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=78.0, section_fit=84.0, core=80.0, summary=82.0, missed=74.0, noise=86.0
- Summary: Counts met in all sections, but key national stories are missed (7th 수급조절위원회: 배추 추가비축·무 비축·마늘 조기수입; 노지감귤 농업재해 인정). Policy carries weak local council and editorial tails, and the 사설 summary mismatches its headline. Pest has a generic education notice. Dist is solid but leans on awards.
- [major] missed_candidate: 정부, 겨울철 배추·무·마늘 수급안정 나서 - The national 수급조절위 decision is the day's top supply/policy item and is absent.
- [moderate] missed_candidate: 겨울장마 피해 본 ‘제주 노지감귤’…농업재해 인정 - It is a concrete disaster designation affecting citrus supply, and it was not selected.
- [moderate] bad_summary: [사설]국산 콩·잡곡 판로 대책 시급하다 - The summary covers 배추·감 and not the headline topic of 콩·잡곡 판로. The source is also low-tier.
- [moderate] weak_core: 농산물 가격 하락에도 농가 소득 지킨다…양구군 최저가격 확정 - A single-county program is too local to serve as core.
- [moderate] promotional_filler: 원주시, 내년 1월 농업인 2,370명 대상 실용교육…사전 신청 없이 참여 ... - This is a generic education notice with no pest risk content.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
