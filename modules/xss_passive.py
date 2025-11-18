import re
from urllib.parse import unquote

def analyze_xss_passive(response):
    """
    فحص XSS بشكل سلبي فقط (لا يقوم بأي استغلال).
    
    المؤشرات تشمل:
    - انعكاس كلمات حساسة داخل الرد
    - وجود سكربتات مشبوهة
    - تواجد onclick/onerror/onload وغيرها
    """

    body = response.text
    url = response.url

    reflections = []
    possible = False

    # -----------------------------------------
    # 1) الكلمات المنعكسة داخل الصفحة
    # -----------------------------------------
    dangerous_inputs = [
        "<script>",
        "</script>",
        "alert(",
        "onerror",
        "onload",
        "onmouseover",
        "<img",
        "<svg",
        "<iframe"
    ]

    for item in dangerous_inputs:
        if item.lower() in body.lower():
            reflections.append(f"انعكاس محتوى مشبوه: {item}")
            possible = True

    # -----------------------------------------
    # 2) انعكاس متغيرات URL داخل الرد
    #    مثال: URL/?q=test -> يظهر في HTML
    # -----------------------------------------
    if "?" in url:
        params = url.split("?")[1]
        for p in params.split("&"):
            key_value = p.split("=")
            if len(key_value) == 2:
                val = unquote(key_value[1])
                if len(val) >= 3 and val.lower() in body.lower():
                    reflections.append(f"انعكاس بارامتر URL داخل الرد: {val}")
                    possible = True

    # -----------------------------------------
    # 3) وجود علامات HTML غير مغلقة
    # -----------------------------------------
    if re.search(r"<[^>]+$", body):
        reflections.append("علامات HTML غير مغلقة — مؤشر XSS.")
        possible = True

    # -----------------------------------------
    # 4) البحث عن JavaScript inline
    # -----------------------------------------
    inline_js = [
        r"<script>.*?</script>",
        r"javascript:",
        r"on[a-z]+=.*?"
    ]

    for pattern in inline_js:
        if re.search(pattern, body, re.IGNORECASE | re.DOTALL):
            reflections.append(f"وجود JavaScript محتمل عبر النمط: {pattern}")
            possible = True

    return {
        "possible": possible,
        "reflections": reflections
    }

