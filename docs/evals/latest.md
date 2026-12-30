## Daily Eval (2026-12-31)
- Overall: **82.76** (warn)
- Operational: **90.19**
- Reader quality: **85.26** (capped; penalty=4.9, cap=95.0, reasons=preferred_slot_underfill)
- Quality gate: **82.76** (needs_major_iteration, editorial_major_issue; editorial=77.0, operational=90.2)
- Scores: completeness=96.4, diversity=98.2, source=96.8, summary=100.0, freshness=100.0, retrieval=82.3, section_fit=98.3, core=64.9, commodity=66.3
- Briefing cards: 19 / Commodity cards: 32
- Sections: supply:4/5 raw=199, policy:5/5 raw=123, dist:5/5 raw=52, pest:5/5 raw=19
- Metrics: title_unique=1.00, domain_diversity=0.68, low_tier=0.16, summary_presence=1.00, summary_numeric=0.84, fresh_72h=1.00, fit_avg=3.91, false_positive=0.00, hard_reader_issues=0, weak_core=0.30, editorial_penalty=1.9, commodity_weak=0.00, commodity_items=8, commodity_active_today=15, commodity_active_today_unlinked=7, commodity_coverage=0.24, commodity_strict_link=0.62, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.62, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **77.00** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 78.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min, no_section_underfill, commodity_board_score_min)
- Section count gate: 98.0 (soft_fallback)
- Components: article_selection=76.0, section_fit=78.0, core=72.0, summary=84.0, missed=74.0, noise=82.0
- Summary: Jeju citrus hail/winter-rain crisis is well covered, but supply has only 4 cards with a weak core (Shine Muscat nutrition piece) despite a deep raw pool. Dist uses a Gwanwi discount-support story in policy as core, includes a farm-machinery plan that fits poorly, and misses the aT flower auction record. Pest relies on a company promo and a pine-wilt forestry item as core.
- [major] weak_core: 가격 떨어져도 영양은 그대로, 샤인머스캣의 재발견 3가지 / 몸값 낮아진... - Lifestyle/nutrition piece with stale September price data. It should not be a supply core.
- [moderate] underfill: supply 4/5 cards - The supply pool has 199 raw candidates, yet only 4 cards were selected.
- [moderate] missed_candidate: aT 양재 화훼공판장, 개장 이래 최대 전망 - This concrete market-operation story (record 106.8B won in auction sales) was left out.
- [moderate] wrong_section: [기획]농기계 산업 생태계 재설계 로드맵 추진 - A mechanization master plan is policy, not distribution, and its fit score is 0.78.
- [moderate] weak_core: 대구 군위군, 정부 농축산물 할인 지원사업 선정... "소비시장 확대" - A local selection notice is weaker than the national TF or Jeju relief package.

### Improvement Hints
- 핵심기사 품질 편차가 큽니다. core 기사에는 low-fit·tail 후보를 쓰지 말고, fit 상위권이면서 실제 이슈성이 강한 기사만 남기세요.
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- raw 후보가 충분한데 선호 카드 수(섹션당 5개)에 못 미친 섹션이 있습니다: supply(-1). 빈 5번째 슬롯에는 고품질 수급·유통 cross-fill 후보를 재검토하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 핵심기사 요약은 행사성 문구를 걷어내고 가격·물량·방제 같은 실제 이슈 변수를 첫 문장에 바로 둔다.
