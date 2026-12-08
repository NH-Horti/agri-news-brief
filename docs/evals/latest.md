## Daily Eval (2026-12-09)
- Overall: **97.68** (pass)
- Operational: **97.86**
- Reader quality: **97.68** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=92.5, freshness=100.0, retrieval=90.0, section_fit=100.0, core=100.0, commodity=99.1
- Briefing cards: 20 / Commodity cards: 43
- Sections: supply:5/5 raw=280, policy:5/5 raw=106, dist:5/5 raw=100, pest:5/5 raw=96
- Metrics: title_unique=1.00, domain_diversity=0.70, low_tier=0.10, summary_presence=1.00, summary_numeric=0.60, fresh_72h=1.00, fit_avg=3.97, false_positive=0.00, hard_reader_issues=0, weak_core=0.00, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=12, commodity_active_today=14, commodity_active_today_unlinked=2, commodity_coverage=0.36, commodity_strict_link=0.92, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.50, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: skipped (openai_quota_unavailable)
- Model: gpt-5.6-sol

### Improvement Hints
- 요약 문장 품질 편차가 큽니다. 품목·지역·수치·대응을 앞 문장에 명시하도록 프롬프트 피드백을 자동 반영하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고, 85~140자 안에서 품목·지역·핵심 변수만 남긴다.
