## Daily Eval (2026-12-30)
- Overall: **93.01** (warn)
- Operational: **95.37**
- Reader quality: **95.01** (clear; penalty=0.4, cap=100.0, reasons=clear)
- Quality gate: **93.01** (needs_major_iteration, editorial_major_issue; editorial=79.0, operational=95.4)
- Scores: completeness=100.0, diversity=89.3, source=100.0, summary=100.0, freshness=100.0, retrieval=90.0, section_fit=95.8, core=84.2, commodity=98.1
- Briefing cards: 20 / Commodity cards: 39
- Sections: supply:5/5 raw=174, policy:5/5 raw=90, dist:5/5 raw=70, pest:5/5 raw=41
- Metrics: title_unique=1.00, domain_diversity=0.55, low_tier=0.15, summary_presence=1.00, summary_numeric=0.90, fresh_72h=1.00, fit_avg=3.96, false_positive=0.00, hard_reader_issues=0, weak_core=0.00, editorial_penalty=0.2, commodity_weak=0.00, commodity_items=11, commodity_active_today=18, commodity_active_today_unlinked=7, commodity_coverage=0.33, commodity_strict_link=0.82, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.45, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **79.00** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 80.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=78.0, section_fit=76.0, core=78.0, summary=86.0, missed=76.0, noise=82.0
- Summary: Counts are met, but several selections are weak. Supply misses the Garak January price outlook and instead carries an interview-style card with negative fit. The '만감류 재배의향' core pick is weak. Dist includes a smart-farm production story and a provincial budget story, while the Jeju citrus weather story and the national price-outlook item would serve readers better. In pest, a company promotional press release is flagged as core.
- [major] missed_candidate: 내년 1월 가락시장, 고추·과일 강세 배추 약세 예측 - A forward-looking national price outlook from 서울시농수산식품공사 is the strongest supply story in the pool, and it was omitted.
- [moderate] weak_core: 황금향보다 단 제주 만감류 3종… 10명 중 8명 재배 의향 - A variety preference survey has limited supply and demand value.
- [moderate] wrong_section: "농산물값 불안 풀 근본 해법은 농협 중심의 산지 조직화 강화" - This is a policy interview with a negative fit score, not a supply story.
- [moderate] promotional_filler: 동방아그로, 과수화상병 공동방제에 제품 5만 개 이상 신청 - This is a company product press release and should not carry the core flag.
- [moderate] wrong_section: 보급형 스마트팜 확대…딸기 경쟁력 제고 - Smart-farm installation is a production story, not distribution.

### Improvement Hints
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
