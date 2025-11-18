# -*- coding: utf-8 -*-

def check_headers(headers):
    """
    الفحص القياسي للهيدرز.
    """
    required = [
        ("Content-Security-Policy", "يحمي من XSS"),
        ("X-Frame-Options", "يمنع Clickjacking"),
        ("Strict-Transport-Security", "يفرض HTTPS"),
        ("X-Content-Type-Options", "يمنع MIME sniffing"),
        ("Referrer-Policy", "يقلل تسريب المعلومات")
    ]

    findings = []

    for header, tip in required:
        if header not in headers:
            findings.append({
                "header": header,
                "status": "missing",
                "severity": "high",
                "tip": tip
            })
        else:
            findings.append({
                "header": header,
                "status": "present",
                "severity": "low",
                "tip": ""
            })

    # Server Banner
    if "Server" in headers:
        findings.append({
            "header": "Server",
            "status": "exposed",
            "severity": "medium",
            "tip": "يفضل إخفاء Banner الخادم"
        })

    return findings


# ======================================================
# هذه الدالة مطلوبة داخل analyzer.py
# ======================================================
def check_security_headers(headers):
    """
    التفاف حول check_headers لتفادي أخطاء الاستيراد.
    """
    return check_headers(headers)

