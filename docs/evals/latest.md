## Daily Eval (2026-12-21)
- Overall: **91.42** (warn)
- Operational: **94.84**
- Reader quality: **94.66** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **91.42** (needs_major_iteration, editorial_major_issue; editorial=79.0, operational=94.8)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=90.0, retrieval=88.1, section_fit=91.1, core=85.0, commodity=88.0
- Briefing cards: 20 / Commodity cards: 64
- Sections: supply:5/5 raw=392, policy:5/5 raw=141, dist:5/5 raw=117, pest:5/5 raw=40
- Metrics: title_unique=1.00, domain_diversity=0.80, low_tier=0.10, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=3.26, false_positive=0.00, hard_reader_issues=0, weak_core=0.00, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=13, commodity_active_today=17, commodity_active_today_unlinked=4, commodity_coverage=0.39, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.77, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **79.05** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 80.60; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=2, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=78.0, section_fit=82.0, core=76.0, summary=85.0, missed=74.0, noise=82.0
- Summary: All four sections carry five cards, but several picks are weak. The pest core is an award story. The supply tail includes an MBN headline roundup and a local advisory. Dist includes a ceremony card and a holiday-schedule notice, while the national distribution-cost survey (유통비용률 47.8%) was missed. The pest pool was thin; the RNA pesticide feature was a better candidate than the award card.
- [major] weak_core: 천안시농업기술센터, 농촌진흥사업 우수기관 최우수상 수상 - This is an institutional award story; fire-blight control appears only as a statistic.
- [moderate] noise: 12월 20일(일) MBN 뉴스센터 주요뉴스 - It is a headline roundup with no concrete data.
- [major] missed_candidate: 지난해 농산물값 1000원 중 478원은 유통비…전년 대비 1.4%p↓ - This national distribution-structure survey is a key dist story and is absent from the brief.
- [moderate] promotional_filler: ‘제4회 케이푸드플러스 수출탑’ 대상에 삼양식품·남해화학 등 7곳 ‘... - An awards ceremony card that overlaps with the policy K-food export card.
- [minor] promotional_filler: 감귤로 세운 ‘금자탑’…지역농협 첫 쾌거 - A local cooperative promotional profile.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
