# -*- coding: utf-8 -*-

def score_findings(info):
    """
    حساب مستوى الخطورة النهائي بناءً على نتائج التحليل.
    """

    score = 0

    # SQL Injection
    if info["sql"].get("possible"):
        score += 3

    # XSS
    if info["xss"].get("possible"):
        score += 3

    # OWASP10
    owasp_issues = info.get("owasp10", {}).get("issues", [])
    score += len(owasp_issues) * 2

    # Exploit-DB
    exploitdb = info.get("exploitdb", {})
    vulns = exploitdb.get("vulns", [])   # ← الإصلاح هنا
    score += len(vulns) * 3

    # API Exposure
    if info.get("api", {}).get("rest"):
        score += 1
    if info.get("api", {}).get("graphql"):
        score += 2

    # SPA (عادة أقل خطورة)
    spa = info.get("spa", {})
    if isinstance(spa, dict) and spa.get("is_spa"):
        score += 1

    # تحديد المستوى النهائي
    if score <= 3:
        level = "منخفض"
    elif score <= 7:
        level = "متوسط"
    else:
        level = "عالي"

    return {
        "score": score,
        "level": level
    }

