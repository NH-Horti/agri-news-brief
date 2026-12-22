"""Cheap, source-text-only editorial guards shared by selection and scoring."""
from __future__ import annotations

import re
import unicodedata


def _text(value: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", value or "")).lower()


def policy_issue_key(title: str) -> str:
    """Group named trade agreements even when no crop appears in the headline.

    Use the headline only: a passing reference in a long article must not
    collapse separate policy stories into the same issue.
    """
    title = _text(title)
    for key, names in (
        ("cptpp", ("cptpp", "포괄적·점진적 환태평양경제동반자협정", "포괄적 점진적 환태평양경제동반자협정")),
        ("rcep", ("rcep", "역내포괄적경제동반자협정")),
    ):
        if any(re.search(r"(?<![a-z])" + re.escape(name) + r"(?![a-z])", title) for name in names):
            return key
    return ""


def remote_weather_feature(title: str, body: str) -> bool:
    """Overseas weather curiosities need an explicit Korean market connection."""
    title, text = _text(title), _text(f"{title} {body}")
    foreign = ("유럽", "벨기에", "프랑스", "독일", "스페인", "미국", "중국", "일본", "태국", "베트남", "호주")
    weather = ("폭염", "가뭄", "이상기후", "이상 기후", "기록적인 고온")
    curiosity = ("악어", "자연부화", "자연 부화", "탁구공", "동물원", "감튀 종주국")
    if not (any(w in title for w in foreign) and any(w in text for w in weather)
            and any(w in title for w in curiosity)):
        return False
    # A country name in the source/agency credit (e.g. 한국일보) is not evidence.
    domestic_link = re.search(
        r"(?:한국|국내|우리나라)(?:의|산|으로|에|에서는|에서)?\s*.{0,35}"
        r"(?:수입|수출|도매|수급|가격|검역|통관)", text
    )
    return domestic_link is None


def remote_weather_crop_story(title: str, body: str) -> bool:
    """Overseas crop-weather reporting is not a domestic crop-risk card.

    The pest/growth-risk section covers Korean field risk. A foreign vineyard
    drought or heatwave story only belongs there with an explicit Korean
    market, quarantine, or trade connection (2026-09-22 "프랑스 와인 말라간다").
    """
    title, text = _text(title), _text(f"{title} {body}")
    foreign = (
        "유럽", "벨기에", "프랑스", "독일", "스페인", "이탈리아", "미국", "중국", "일본",
        "태국", "베트남", "호주", "브라질", "인도", "칠레", "뉴질랜드", "캘리포니아",
    )
    weather = ("폭염", "가뭄", "이상기후", "이상 기후", "기록적인 고온", "기록적 폭염", "홍수", "한파", "서리")
    if not (any(w in title for w in foreign) and any(w in text for w in weather)):
        return False
    if any(w in title for w in ("검역", "수입", "수출", "국내", "한국", "우리나라")):
        return False
    domestic_link = re.search(
        r"(?:한국|국내|우리나라)(?:의|산|으로|에|에서는|에서)?\s*.{0,35}"
        r"(?:수입|수출|도매|수급|가격|검역|통관)", text
    )
    return domestic_link is None


def export_ceremony_filler(title: str, body: str) -> bool:
    """A first shipment's tonnage alone does not establish market impact."""
    title, text = _text(title), _text(f"{title} {body}")
    if "수출" not in title or not re.search(r"첫\s*수출|수출\s*(?:기념|선적|상차)식|수출길", title):
        return False
    if not any(w in text for w in ("상차식", "선적식", "기념식", "첫 수출", "첫수출")):
        return False
    # Preserve measured changes and practical trade constraints, not aspirational
    # prose about opening markets or expanding sales.
    operational = any(w in text for w in (
        "검역 요건", "검역요건", "검역 협상", "통관 지연", "물류비", "미수금",
        "계약 단가", "계약단가", "수출 중단", "수출 재개", "잔류농약 기준",
    ))
    measured_change = re.search(r"(?:전년|지난해|작년|전월).{0,65}\d+(?:\.\d+)?\s*%", text)
    # A standing supply channel (weekly/monthly/annual or contracted volume) or a
    # large first shipment is market information for a horticultural supply desk,
    # even when the article is framed around a ceremony.
    recurring_volume = re.search(
        r"(?:매주|매월|월\s?\d+회|주\s?\d+회|연간|연\s?\d+회|정기(?:적으로)?|계약(?:량|물량|재배)?)"
        r".{0,25}\d+(?:\.\d+)?\s*(?:톤|t|kg|㎏|상자|박스)",
        text,
    )
    large_shipment = any(
        float(m.group(1)) >= 30
        for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(?:톤|t)(?![a-z])", text)
    )
    return not (operational or measured_change or recurring_volume or large_shipment)


# 병해충·생육위험 지면의 제목 신호. main.py 의 pest 코어 강등 규칙과 편집 모델에 넘기는 후보 목록이
# 같은 어휘를 쓴다.
PEST_ACTIVE_RISK_TITLE_TERMS = (
    "방제", "발생", "확산", "피해", "예찰", "비상", "주의", "경보", "감염", "고사",
    "매몰", "확진", "냉해", "우박", "일소", "침수", "차단", "열과", "낙과",
)
# 위험 신호 어휘가 제목에 있어도 기사의 본론이 행사·실적·기부인 경우
# (예: "우박 피해 농가에 성금 기탁", "과수화상병 예방 교육", "농촌진흥사업 우수기관 선정").
PEST_SOFT_NEWS_TITLE_TERMS = (
    "수상", "시상", "포상", "표창", "우수기관", "최우수", "우수상", "선정",
    "교육", "설명회", "특강", "워크숍", "견학",
    "성금", "기탁", "기부", "전달", "후원",
    "접수", "신청", "모집",
)


def pest_candidate_priority(title: str) -> int:
    """병해충 후보를 보여 줄 순서: 2 = 위험 신호가 본론, 1 = 판단 불가, 0 = 행사·실적·기부.

    2026-12-18~22 pest raw 에는 위험 신호가 있는 서로 다른 사건이 13~21건 있었는데, 점수 상위
    10건은 직원 포상·시상식·우수기관 선정·영농 교육이 차지했다. 편집 모델은 그 10건에서만 고르므로
    교체안이 채움 기사를 넣었고 평가가 off_topic/noise 로 다시 지목했다.
    """
    text = _text(title)
    active = any(term in text for term in PEST_ACTIVE_RISK_TITLE_TERMS)
    soft = any(term in text for term in PEST_SOFT_NEWS_TITLE_TERMS)
    if active and not soft:
        return 2
    if soft and not active:
        return 0
    return 1

