## Daily Eval (2026-12-29)
- Overall: **89.76** (warn)
- Operational: **94.55**
- Reader quality: **92.69** (clear; penalty=1.9, cap=100.0, reasons=clear)
- Quality gate: **89.76** (needs_major_iteration, editorial_major_issue; editorial=75.3, operational=94.5)
- Scores: completeness=100.0, diversity=92.0, source=60.0, summary=100.0, freshness=100.0, retrieval=88.1, section_fit=95.8, core=90.5, commodity=96.1
- Briefing cards: 20 / Commodity cards: 25
- Sections: supply:5/5 raw=258, policy:5/5 raw=101, dist:5/5 raw=72, pest:5/5 raw=35
- Metrics: title_unique=1.00, domain_diversity=0.90, low_tier=0.25, summary_presence=1.00, summary_numeric=0.90, fresh_72h=1.00, fit_avg=3.06, false_positive=0.00, hard_reader_issues=0, weak_core=0.17, editorial_penalty=0.2, commodity_weak=0.00, commodity_items=7, commodity_active_today=11, commodity_active_today_unlinked=4, commodity_coverage=0.21, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.57, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **75.30** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 76.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=72.0, section_fit=72.0, core=75.0, summary=84.0, missed=74.0, noise=78.0
- Summary: The briefing has a full slate of 20 cards, but the Jeju hail and winter-rain support package is spread across four cards in three sections. Dist leads with an NH promo-style local story and includes a smart-farm item that is not a distribution story. Supply misses the YTN winter-rain crop-damage story, and pest misses a concrete snow damage story. Summaries are factual and numeric.
- [major] duplicate_story: 제주 농가 피해, 제주 지원 확대에도 "내일의 부채 만들 뿐" - The Jeju support package and farmer protest appear in policy 3 times, plus once each in supply and pest.
- [moderate] duplicate_story: 제주도, 호우·우박·겨울장마 농업재해 피해농가 긴급 지원 확대 - This is the same support package already covered in policy and supply.
- [moderate] weak_core: 완주 삼례농협, 겨울감자 육성부터 판매까지…농가소득 ‘든든’ - This is a local cooperative profile and too weak to serve as a dist core.
- [moderate] wrong_section: 경남 진주수곡농협, 보급형 스마트팜 추진 ‘경남 1위’ - Smart-farm adoption is a production story, not a distribution story.
- [minor] wrong_section: 안동시, 150억 원 규모 과수 거점 산지 유통 센터 건립…사과 유통 경쟁력 ... - An APC construction project is a distribution-infrastructure story.

### Improvement Hints
- 최하위 매체 비중이 높습니다. 섹션당 tier-1 1건, 전체 20% 이하를 목표로 하고 같은 이슈의 tier-2+ 원문으로 교체하세요.
- 리콜 시드 결손이 보입니다: pest. query seed 보강 또는 Google/HF 보조 리콜을 검토하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
