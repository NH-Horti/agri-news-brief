## Daily Eval (2026-12-03)
- Overall: **95.49** (pass)
- Operational: **95.49**
- Reader quality: **95.49** (clear; penalty=0.0, cap=100.0, reasons=clear)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=88.0, freshness=100.0, retrieval=83.7, section_fit=100.0, core=83.8, commodity=97.0
- Briefing cards: 20 / Commodity cards: 28
- Sections: supply:5/5 raw=318, policy:5/5 raw=168, dist:5/5 raw=68, pest:5/5 raw=29
- Metrics: title_unique=1.00, domain_diversity=0.80, low_tier=0.15, summary_presence=1.00, summary_numeric=0.85, fresh_72h=1.00, fit_avg=3.51, false_positive=0.00, hard_reader_issues=0, weak_core=0.29, editorial_penalty=0.0, commodity_weak=0.00, commodity_items=5, commodity_active_today=13, commodity_active_today_unlinked=8, commodity_coverage=0.15, commodity_strict_link=0.80, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.40, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: skipped (openai_quota_unavailable)
- Model: gpt-5.6-sol

### Improvement Hints
- 핵심기사 품질 편차가 큽니다. core 기사에는 low-fit·tail 후보를 쓰지 말고, fit 상위권이면서 실제 이슈성이 강한 기사만 남기세요.
- 품목 보드 대표 품목 수가 적습니다. 다만 weak fallback으로 채우지 말고, 품목명+이슈가 제목에 함께 드러나는 후보를 리콜 쿼리에서 보강하세요.
- 요약 문장 품질 편차가 큽니다. 품목·지역·수치·대응을 앞 문장에 명시하도록 프롬프트 피드백을 자동 반영하세요.
- 리콜 시드 결손이 보입니다: supply, pest. query seed 보강 또는 Google/HF 보조 리콜을 검토하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고, 85~140자 안에서 품목·지역·핵심 변수만 남긴다.
- 핵심기사 요약은 행사성 문구를 걷어내고 가격·물량·방제 같은 실제 이슈 변수를 첫 문장에 바로 둔다.
