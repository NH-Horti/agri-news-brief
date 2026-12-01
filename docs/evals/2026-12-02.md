## Daily Eval (2026-12-02)
- Overall: **80.06** (warn)
- Operational: **86.12**
- Reader quality: **80.06** (clear; penalty=6.1, cap=100.0, reasons=clear)
- Scores: completeness=100.0, diversity=84.0, source=20.0, summary=88.0, freshness=100.0, retrieval=86.2, section_fit=88.8, core=90.0, commodity=99.1
- Briefing cards: 20 / Commodity cards: 30
- Sections: supply:5/5 raw=270, policy:5/5 raw=78, dist:5/5 raw=71, pest:5/5 raw=52
- Metrics: title_unique=1.00, domain_diversity=0.90, low_tier=0.35, summary_presence=1.00, summary_numeric=0.80, fresh_72h=1.00, fit_avg=3.36, false_positive=0.00, hard_reader_issues=0, weak_core=0.12, editorial_penalty=0.2, commodity_weak=0.00, commodity_items=10, commodity_active_today=16, commodity_active_today_unlinked=6, commodity_coverage=0.30, commodity_strict_link=0.90, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.50, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: skipped (openai_quota_unavailable)
- Model: gpt-5.6-sol

### Improvement Hints
- 최하위 매체 비중이 높습니다. 섹션당 tier-1 1건, 전체 20% 이하를 목표로 하고 같은 이슈의 tier-2+ 원문으로 교체하세요.
- 요약 문장 품질 편차가 큽니다. 품목·지역·수치·대응을 앞 문장에 명시하도록 프롬프트 피드백을 자동 반영하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.
- 농업과 무관한 기사가 브리핑에 포함되어 있습니다 (비율 5%). 해외 경제지표, 관광 홍보, 비농업 기사가 선정되지 않도록 is_relevant 게이트를 점검하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고, 85~140자 안에서 품목·지역·핵심 변수만 남긴다.
