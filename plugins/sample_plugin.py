"""
Sample Plugin for STANKY-WebAssessor
====================================

هذا مثال يوضح كيفية بناء Plugin
يمكنه إضافة وظائف تحليل إضافية دون لمس الكود الأساسي.

كل Plugin يجب أن يحتوي:
- متغير NAME
- متغير DESCRIPTION
- دالة run(url, response) → ترجع قائمة بالـ findings

"""

NAME = "robots_checker"
DESCRIPTION = "فحص ملف robots.txt (قانوني 100%)"


import requests
from urllib.parse import urljoin


def run(base_url, response):
    """
    هذه الإضافة تفحص robots.txt إذا وجد
    وتعيد نتائج بسيطة.
    """

    findings = []

    robots_url = urljoin(base_url, "/robots.txt")

    try:
        r = requests.get(robots_url, timeout=5)
        if r.status_code == 200:
            findings.append({
                "item": "robots.txt",
                "status": "found",
                "info": f"تم العثور على robots.txt: {robots_url}"
            })

            # تحليل محتويات robots.txt
            lines = r.text.split("\n")
            for line in lines:
                if "Disallow" in line:
                    findings.append({
                        "item": "robots_disallow",
                        "status": "notice",
                        "info": f"مسار محجوب: {line}"
                    })
        else:
            findings.append({
                "item": "robots.txt",
                "status": "missing",
                "info": "لا يوجد ملف robots.txt"
            })

    except:
        findings.append({
            "item": "robots.txt",
            "status": "error",
            "info": "تعذر الوصول إلى robots.txt"
        })

    return findings

