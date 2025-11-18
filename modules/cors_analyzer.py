def analyze_cors(response):
    """
    تحليل إعدادات CORS بشكل بسيط للكشف عن الإعدادات الضعيفة.
    هذا الفحص سلبي وآمن ولا يقوم بأي استغلال.
    """

    headers = response.headers
    result = {
        "enabled": False,
        "allow_origin": None,
        "allow_methods": None,
        "allow_credentials": None,
        "issues": []
    }

    # هل CORS مفعل؟
    if "Access-Control-Allow-Origin" in headers:
        result["enabled"] = True
        result["allow_origin"] = headers.get("Access-Control-Allow-Origin")
        result["allow_methods"] = headers.get("Access-Control-Allow-Methods", "")
        result["allow_credentials"] = headers.get("Access-Control-Allow-Credentials", "")

        # ⚠ الخطر: السماح للجميع (*)
        if result["allow_origin"] == "*":
            result["issues"].append("CORS allows any origin (*) — خطر في المواقع التي تحتوي بيانات حساسة.")

        # ⚠ السماح مع Credentials
        if result["allow_credentials"] == "true" and result["allow_origin"] == "*":
            result["issues"].append("CORS Misconfiguration: السماح بـ Credentials مع '*' — خطير جداً.")

    else:
        result["issues"].append("CORS غير مفعل — هذا طبيعي في أغلب المواقع.")

    return result

