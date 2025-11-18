import re
import requests
from urllib.parse import urljoin

def detect_graphql(response):
    """
    فحص وجود GraphQL endpoint بشكل سلبي (بدون استغلال).
    يتم البحث عن:
    - /graphql
    - /api/graphql
    - كلمة "GraphQL" داخل الصفحة
    - introspection responses
    """

    url = response.url
    base = url.rstrip("/")

    possible_paths = [
        "/graphql",
        "/api/graphql",
        "/v1/graphql",
        "/api/v1/graphql",
    ]

    found = False
    endpoint = None
    indicators = []

    # -----------------------------------------
    # 1) البحث داخل محتوى الصفحة HTML
    # -----------------------------------------
    if re.search(r"graphql", response.text, re.IGNORECASE):
        indicators.append("تم العثور على كلمة GraphQL داخل الصفحة.")
        found = True

    # -----------------------------------------
    # 2) تجربة مسارات GraphQL الشائعة
    # -----------------------------------------
    for path in possible_paths:
        test_url = urljoin(base, path)
        try:
            r = requests.post(test_url, json={"query": "{__typename}"}, timeout=3)

            if r.status_code in [200, 400]:  # typical GraphQL behavior
                if "errors" in r.text or "__typename" in r.text:
                    indicators.append(f"GraphQL endpoint detected: {test_url}")
                    endpoint = test_url
                    found = True
                    break
        except:
            continue

    # -----------------------------------------
    # 3) الكشف النهائي
    # -----------------------------------------
    return {
        "found": found,
        "endpoint": endpoint,
        "indicators": indicators
    }

