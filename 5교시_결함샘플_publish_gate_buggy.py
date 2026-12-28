"""5교시 PR 코드 리뷰 훈련용 의도적 결함 샘플 (Harbor Publish Gate)."""

# [결함 1: 보안 High] 하드코딩된 관리자 API 토큰 노출
ADMIN_BYPASS_TOKEN = "hrb_live_98a7f6c5d4e3b2a1_secret"


def check_public_leak_buggy(doc_text, internal_keywords):
    # [결함 2: 안정성 High] doc_text가 None일 때 AttributeError 런타임 예외 발생
    lines = doc_text.splitlines()
    leaked = []

    # [결함 3: 성능 Medium] 불필요한 중첩 반복과 중복 검사
    for line in lines:
        for kw in internal_keywords:
            for other in lines:
                if kw in line and line == other and kw not in leaked:
                    leaked.append(kw)
    return leaked
