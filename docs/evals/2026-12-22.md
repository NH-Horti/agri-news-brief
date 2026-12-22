## Daily Eval (2026-12-22)
- Overall: **89.32** (warn)
- Operational: **96.47**
- Reader quality: **94.67** (clear; penalty=1.8, cap=100.0, reasons=clear)
- Quality gate: **89.32** (needs_major_iteration, editorial_major_issue; editorial=75.6, operational=96.5)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=85.0, section_fit=98.6, core=90.9, commodity=89.4
- Briefing cards: 20 / Commodity cards: 31
- Sections: supply:5/5 raw=280, policy:5/5 raw=116, dist:5/5 raw=84, pest:5/5 raw=38
- Metrics: title_unique=1.00, domain_diversity=0.85, low_tier=0.15, summary_presence=1.00, summary_numeric=1.00, fresh_72h=1.00, fit_avg=3.89, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=1.0, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.73, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **75.60** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 76.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=3, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=72.0, section_fit=75.0, core=78.0, summary=85.0, missed=72.0, noise=72.0
- Summary: Counts are met, but the Jeju hail support package appears three times (policy #8, pest #16, pest #20), and the Chungbuk 62억 supply-management budget also appears three times (supply #1, #5, policy #9). This duplication crowds out better candidates, such as the 노지감귤 농업재해 인정 story and the 제주 2차 피해 (병해·부피과) story. The policy core and the dist tail are reasonable, but the pest section leans on support-package stories rather than actual disease or pest risk.
- [major] duplicate_story: 충북도 농산물 수급 관리 예산 4배 늘었다 - This is the same Chungbuk 62억 story already used as the supply #1 core card.
- [major] duplicate_story: 충북도, 농산물 수급 안정에 62억원 투입…광역관리체계 가동 - This is a third copy of the Chungbuk budget story, placed in a different section.
- [major] duplicate_story: 우박피해 농가에 63억 긴급지원…875억 특별융자도 - It duplicates pest #16 and policy #8, which cover the same Jeju hail package.
- [moderate] duplicate_story: 우박 피해 농사 복귀, 제주도 특별대책 추진 - The same hail package is already covered in pest #16, and the TF card also covers it.
- [moderate] weak_core: 제주도, 우박 피해 농가 경영안정 특별 지원대책 추진 - This is a financial support package, not a pest or growth-risk story.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (policy_wrong_section=5%, promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
