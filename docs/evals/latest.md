## Daily Eval (2026-12-21)
- Overall: **86.67** (warn)
- Operational: **92.41**
- Reader quality: **90.55** (clear; penalty=1.9, cap=100.0, reasons=clear)
- Quality gate: **86.67** (needs_major_iteration, editorial_major_issue; editorial=76.5, operational=92.4)
- Scores: completeness=100.0, diversity=92.0, source=60.0, summary=100.0, freshness=90.0, retrieval=88.1, section_fit=92.5, core=91.5, commodity=88.0
- Briefing cards: 20 / Commodity cards: 63
- Sections: supply:5/5 raw=392, policy:5/5 raw=141, dist:5/5 raw=117, pest:5/5 raw=40
- Metrics: title_unique=1.00, domain_diversity=0.70, low_tier=0.25, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=2.73, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=0.2, commodity_weak=0.00, commodity_items=13, commodity_active_today=17, commodity_active_today_unlinked=4, commodity_coverage=0.39, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.85, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **76.50** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 78.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=2, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=76.0, section_fit=78.0, core=70.0, summary=86.0, missed=74.0, noise=78.0
- Summary: Counts are met, but core picks are uneven. The pest core is an award story, and a donation story is also flagged core. Supply leads with a regional program while the national 수급조절위원회 story sits non-core. The pest section also stacks hail stories while skipping the 칠곡 emergency control story. Dist includes a 총회 filler card while the 조천농협 세척무 출하 story was left out.
- [major] weak_core: 천안시농업기술센터, 농촌진흥사업 우수기관 최우수상 수상 - This is an institutional award story, not a pest risk. It should be demoted from core.
- [major] weak_core: 강원농축협, 제주 우박 피해 농가 에 성금 1000만원 기탁 - A donation story should not be core and adds little to growth-risk coverage. It should be demoted from core.
- [moderate] weak_core: 겨울배추는 과잉 마늘은 부족…정부, 농산물 수급 안정 대책 추진 - The national 수급조절위 decision is the top supply story, yet it is non-core while a regional program leads. It should be promoted to core.
- [moderate] missed_candidate: 칠곡군, 시설과채류 재배농가에 긴급 방제약제 지원 - This is a concrete emergency pest-control response tied to recent rain and low sunlight, yet it was not selected.
- [moderate] promotional_filler: 월항농협 참외공선출하회 정기총회…고품질·안전농산물 생산 힘 모으기... - A local general-meeting event has little distribution substance.

### Improvement Hints
- 최하위 매체 비중이 높습니다. 섹션당 tier-1 1건, 전체 20% 이하를 목표로 하고 같은 이슈의 tier-2+ 원문으로 교체하세요.
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
