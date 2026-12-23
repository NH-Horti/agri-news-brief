## Daily Eval (2026-12-24)
- Overall: **96.28** (pass)
- Operational: **96.46**
- Reader quality: **96.28** (clear; penalty=0.2, cap=100.0, reasons=clear)
- Quality gate: **96.28** (target_met, all_targets_met; editorial=83.8, operational=96.5)
- Scores: completeness=100.0, diversity=92.4, source=80.0, summary=100.0, freshness=100.0, retrieval=89.4, section_fit=100.0, core=82.5, commodity=100.0
- Briefing cards: 20 / Commodity cards: 62
- Sections: supply:5/5 raw=221, policy:5/5 raw=96, dist:5/5 raw=83, pest:5/5 raw=69
- Metrics: title_unique=1.00, domain_diversity=0.65, low_tier=0.20, summary_presence=1.00, summary_numeric=1.00, fresh_72h=1.00, fit_avg=4.16, false_positive=0.00, hard_reader_issues=0, weak_core=0.10, editorial_penalty=0.1, commodity_weak=0.00, commodity_items=11, commodity_active_today=17, commodity_active_today_unlinked=6, commodity_coverage=0.33, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.45, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **83.80** (daily target 82, tier=daily_pass, target_met)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 84.00; authoritative method=weighted_components_v1
- Acceptance: pass (blocking=0, major=0, reasons=clear)
- Section count gate: 100.0 (target_met)
- Components: article_selection=84.0, section_fit=82.0, core=85.0, summary=86.0, missed=80.0, noise=86.0
- Summary: Solid briefing with all sections filled at 5. Main weaknesses: the policy section duplicates the 밥상물가 토론회 theme across two cards and carries a sapples/pears production story better suited to supply. Dist has local filler (옥천 작목반, 나주 공모) while a stronger candidate (겨울 이상기후 병해충/딸기 수출 차질) went unused. Pest stacks three 제주 우박 cards and misses the national 토마토 바이러스 spread update.
- [moderate] duplicate_theme: 국민도 정책도 '밥상물가' 허상 떨쳐내야 - Same 23일 국회 밥상물가 토론회 theme as the core nongmin card.
- [moderate] wrong_section: 사과 · 배 9.8% 더 수확⋯설 과일 공급에 숨통 - This is a production/supply statistics story, and it overlaps the supply 가을배추·사과배 card.
- [moderate] promotional_filler: 옥천 청산 농협 복숭아 농가들, 농가 소득 지지 방안 모색 - A local 작목반 year-end meeting with weak distribution significance.
- [minor] promotional_filler: 나주시, 원예농산물 유통시설 현대화 '박차' - A local grant announcement of small scale.
- [moderate] duplicate_theme: 수확철에 버릴 감귤부터 딴다… 제주, 우박 피해 농가에 하루 400명 투입 - This is the third 제주 우박 card, alongside the 특별재난지역 card and the policy TF card.

### Improvement Hints
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=5%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
