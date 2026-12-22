## Daily Eval (2026-12-22)
- Overall: **94.16** (warn)
- Operational: **96.52**
- Reader quality: **96.16** (clear; penalty=0.4, cap=100.0, reasons=clear)
- Quality gate: **94.16** (needs_iteration, editorial_major_issue; editorial=80.4, operational=96.5)
- Scores: completeness=100.0, diversity=100.0, source=100.0, summary=100.0, freshness=100.0, retrieval=85.0, section_fit=98.6, core=81.2, commodity=88.0
- Briefing cards: 20 / Commodity cards: 31
- Sections: supply:5/5 raw=280, policy:5/5 raw=116, dist:5/5 raw=84, pest:5/5 raw=38
- Metrics: title_unique=1.00, domain_diversity=0.70, low_tier=0.10, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=3.81, false_positive=0.00, hard_reader_issues=0, weak_core=0.10, editorial_penalty=0.2, commodity_weak=0.00, commodity_items=11, commodity_active_today=14, commodity_active_today_unlinked=3, commodity_coverage=0.33, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.82, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **80.40** (daily target 82, tier=needs_iteration, needs_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 80.50; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=80.0, section_fit=80.0, core=76.0, summary=86.0, missed=82.0, noise=80.0
- Summary: All four sections are full, but the Jeju hail story is spread across three cards in policy and pest. Supply leads with a local Jeju enforcement item while the national 수급조절위원회 package sits third. Supply and dist carry weak tails: a provincial award and an NH support grant.
- [moderate] weak_core: 월동무 제값받기 안간힘…제주시, 비규격·톤백 출하 집중단속 - This is local enforcement. The national 배추·무·마늘 수급대책 should lead the section.
- [major] duplicate_theme: 서귀포 우박 피해 5740㏊…제주도, 긴급 지원 가동 - It repeats the 63억/875억 Jeju hail support package already carried by the pest core card.
- [moderate] duplicate_theme: 농식품부 이상기상 대응 TF 첫 조치, 제주 우박 피해 감귤농가 지원 - This is the third Jeju hail card. The TF itself is policy-natured.
- [moderate] promotional_filler: 포항시, 7개 농협 손잡고 농산물 판로 넓혔다…경북도 시책평가 우수상 - A local award with no supply signal. It also sits in the wrong section, since it is distribution content.
- [minor] promotional_filler: 인제농협, 공선출하회 육성자금 3000만원 지원 - A small local grant of weak value as a dist tail.

### Improvement Hints
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 각 기사 요약은 2문장으로 유지하고 첫 문장에 품목·지역·핵심 이슈를 바로 적는다.
- 기사에 수치가 있으면 1개 이상 남기고, 없으면 대응 주체나 시점을 분명히 적는다.
- 비슷한 시작 표현을 반복하지 말고 원인과 대응을 분리해서 간결하게 쓴다.
