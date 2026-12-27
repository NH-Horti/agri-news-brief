## Daily Eval (2026-12-28)
- Overall: **93.37** (warn)
- Operational: **95.37**
- Reader quality: **95.37** (clear; penalty=0.0, cap=100.0, reasons=clear)
- Quality gate: **93.37** (needs_major_iteration, editorial_major_issue; editorial=79.7, operational=95.4)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=91.4, retrieval=93.1, section_fit=100.0, core=67.5, commodity=88.0
- Briefing cards: 20 / Commodity cards: 37
- Sections: supply:5/5 raw=356, policy:5/5 raw=173, dist:5/5 raw=106, pest:5/5 raw=59
- Metrics: title_unique=1.00, domain_diversity=0.70, low_tier=0.05, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=5.01, false_positive=0.00, hard_reader_issues=0, weak_core=0.27, editorial_penalty=0.0, commodity_weak=0.00, commodity_items=15, commodity_active_today=20, commodity_active_today_unlinked=5, commodity_coverage=0.45, commodity_strict_link=0.93, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.80, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **79.70** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 80.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=80.0, section_fit=78.0, core=76.0, summary=80.0, missed=84.0, noise=82.0
- Summary: All sections filled to 5. Main weaknesses: duplicated TF 2nd-meeting story in policy (MT and 농수축산 farmnmarket both core), a third TF story in pest, the 중앙 summary carrying paywall boilerplate, policy-type items (충북 수급예산) placed in dist, and a stale-ish 연합 piece leading pest. The pest section is weather-damage heavy with no live pest/disease risk story.
- [major] duplicate_story: 농식품부 , 이상기상 대응 생산 지원 강화 - Same 24일 TF 2차 회의 as the MT card; both flagged core.
- [moderate] duplicate_theme: 이상기상 상시화에 정부 '비상 대응체계' 가동 - Third card on the same TF, here the 18일 launch meeting; it is policy, not pest.
- [moderate] bad_summary: 때 아닌 ‘겨울 장마’…여의도 43배 밭이 ‘쑥대밭’ - Summary opens with 'Close 더중앙플러스 시작하기' paywall boilerplate.
- [moderate] wrong_section: 충북도, 내년 농산물 수급 관리 '62억' 투입 - This is a regional supply-control budget, not a distribution or market-operation story.
- [moderate] weak_core: 때 아닌 ‘겨울 장마’…여의도 43배 밭이 ‘쑥대밭’ - This is a crop-damage feature with a broken summary; it is weaker than the market items.

### Improvement Hints
- 핵심기사 품질 편차가 큽니다. core 기사에는 low-fit·tail 후보를 쓰지 말고, fit 상위권이면서 실제 이슈성이 강한 기사만 남기세요.
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.

### Next Summary Feedback
- 핵심기사 요약은 행사성 문구를 걷어내고 가격·물량·방제 같은 실제 이슈 변수를 첫 문장에 바로 둔다.
