## Daily Eval (2026-12-21)
- Overall: **90.64** (warn)
- Operational: **93.98**
- Reader quality: **93.62** (clear; penalty=0.4, cap=100.0, reasons=clear)
- Quality gate: **90.64** (needs_major_iteration, editorial_major_issue; editorial=75.1, operational=94.0)
- Scores: completeness=100.0, diversity=96.0, source=80.0, summary=100.0, freshness=90.0, retrieval=88.1, section_fit=92.5, core=82.1, commodity=88.0
- Briefing cards: 20 / Commodity cards: 63
- Sections: supply:5/5 raw=392, policy:5/5 raw=141, dist:5/5 raw=117, pest:5/5 raw=40
- Metrics: title_unique=1.00, domain_diversity=0.70, low_tier=0.20, summary_presence=1.00, summary_numeric=0.95, fresh_72h=1.00, fit_avg=2.73, false_positive=0.00, hard_reader_issues=0, weak_core=0.25, editorial_penalty=0.2, commodity_weak=0.00, commodity_items=13, commodity_active_today=17, commodity_active_today_unlinked=4, commodity_coverage=0.39, commodity_strict_link=1.00, commodity_false_link=0.00, commodity_pool_false_link=0.00, commodity_dominant_section=0.85, semantic_penalty=0.0


### Editorial Shadow Eval
- Editorial: **75.10** (daily target 82, tier=needs_major_iteration, needs_major_iteration)
- Model: claude-opus-5-5 (resolved claude-opus-5-5)
- Model-reported score: 76.00; authoritative method=weighted_components_v1
- Acceptance: needs_iteration (blocking=0, major=1, reasons=editorial_score_min, no_major_issues, critical_components_min, all_components_min, commodity_board_score_min)
- Section count gate: 100.0 (target_met)
- Components: article_selection=74.0, section_fit=76.0, core=70.0, summary=84.0, missed=72.0, noise=78.0
- Summary: Counts are met, but several picks are weak. Pest uses a donation story as core and an award filler. Dist carries a local general meeting. Policy includes nongmin cooperative-profile features. The hail/citrus theme repeats across supply, policy and pest. Stronger candidates were missed: the hani El Niño price story, the Jeju Jochon washed-radish shipment, and the Chilgok emergency control support.
- [major] weak_core: 강원농축협, 제주 우박 피해 농가 에 성금 1000만원 기탁 - A donation item lacks control or risk information, so it is not core-worthy.
- [moderate] promotional_filler: 영천시, 농촌진흥사업 종합평가 5년 연속 우수기관 선정 - This is an institutional award story, not a pest or growth risk.
- [moderate] promotional_filler: 월항농협 참외공선출하회 정기총회…고품질·안전농산물 생산 힘 모으기... - A routine general meeting has no distribution substance.
- [moderate] missed_candidate: ‘슈퍼 엘니뇨’의 겨울…딸기값 한 달 새 42%↓ 애호박 평년보다 62%↑ - This is a strong national price-movement story and was left unselected.
- [minor] wrong_section: [박윤옥 논설위원] 우박 맞은 감귤 밭, 기후위기의 경제적 대가 - It is an opinion column and duplicates the hail theme; it is not supply data.

### Improvement Hints
- 핵심기사 품질 편차가 큽니다. core 기사에는 low-fit·tail 후보를 쓰지 말고, fit 상위권이면서 실제 이슈성이 강한 기사만 남기세요.
- 품목 보드 대표기사가 품목 핵심 이슈를 충분히 대변하지 못합니다. 제목에서 품목명과 수급·가격·병해충 신호가 함께 보이는 기사, representative rank 상위 후보, 비수급 섹션의 직접 이슈 후보를 우선하세요.
- 편집 품질상 약한 기사 선택이 감지되었습니다 (promotional_filler=10%). 운영 자동 피드백에는 바로 반영하지 말고, 코어 기사 demotion과 섹션별 soft penalty로 미세 조정하세요.

### Next Summary Feedback
- 핵심기사 요약은 행사성 문구를 걷어내고 가격·물량·방제 같은 실제 이슈 변수를 첫 문장에 바로 둔다.
