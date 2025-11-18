# -*- coding: utf-8 -*-
import re

def analyze_owasp10(resp):

    body = resp.text.lower()
    headers = {k.lower(): v.lower() for k, v in resp.headers.items()}

    issues = []

    # قاعدة بيانات OWASP كاملة
    owasp_db = {

        # ========================
        # A05 — Security Misconfiguration
        # ========================
        "server_misconfiguration": {
            "id": "A05",
            "name": "Security Misconfiguration",
            "risk": "medium",
            "desc": "الخادم يكشف نوعه أو نسخته، مما يساعد المهاجم في إيجاد ثغرات معروفة.",
            "exploit": "https://www.exploit-db.com/",
            "doc": "https://cybertalents.com/blog/security-misconfiguration-ar",
            "official": "https://owasp.org/Top10/A05_2021-Security_Misconfiguration/",
            "tip": "قم بإخفاء Banner الخادم، وتعطيل الملفات الافتراضية، والتأكد من ضبط الصلاحيات."
        },

        # ========================
        # A02 — Sensitive Data Exposure
        # ========================
        "sensitive_keywords": {
            "id": "A02",
            "name": "Sensitive Data Exposure",
            "risk": "high",
            "desc": "تم العثور على كلمات حساسة مثل password, token, api_key داخل الصفحة.",
            "exploit": "https://www.exploit-db.com/exploits/50157",
            "doc": "https://infosec4arab.net/owasp-top-10-a02/",
            "official": "https://owasp.org/Top10/A02_2021-Cryptographic_Failures/",
            "tip": "لا تضع أي بيانات حساسة في HTML أو جافاسكربت، استخدم تشفير قوي واستدعاءات Backend."
        },

        # ========================
        # A07 — Identification & Authentication Failures
        # ========================
        "admin_keywords": {
            "id": "A07",
            "name": "Identification & Authentication Failures",
            "risk": "medium",
            "desc": "تم العثور على كلمات أو صفحات تشير إلى لوحة التحكم أو المستخدمين.",
            "exploit": "https://www.exploit-db.com/exploits/50237",
            "doc": "https://infosec4arab.net/owasp-top-10-a07/",
            "official": "https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/",
            "tip": "استخدم حماية IP – CAPTCHA – MFA – Session قصيرة – حماية ضد Brute Force."
        },

        # ========================
        # A09 — Logging & Monitoring Failures
        # ========================
        "log_traces": {
            "id": "A09",
            "name": "Security Logging & Monitoring Failures",
            "risk": "low",
            "desc": "تم العثور على آثار Debug أو كلمات Log داخل الصفحة.",
            "exploit": "https://www.exploit-db.com/",
            "doc": "https://cybertalents.com/blog/security-logging-monitoring-failures-ar",
            "official": "https://owasp.org/Top10/A09_2021-Security_Logging_and_Monitoring_Failures/",
            "tip": "لا تعرض أي رسائل Debug في الواجهة، وخصص نظام مركزي لتجميع السجلات."
        }
    }

    detected = []

    # =========== A05 — Misconfiguration ===========
    if "server" in headers and headers["server"].strip():
        detected.append(owasp_db["server_misconfiguration"])

    # =========== A02 — Sensitive Data Exposure ===========
    sensitive_words = ["password", "token", "api_key", "secret", "passwd"]
    if any(w in body for w in sensitive_words):
        detected.append(owasp_db["sensitive_keywords"])

    # =========== A07 — Admin pages / login leakage ===========
    admin_words = ["admin", "dashboard", "cpanel", "superuser", "login"]
    if any(w in body for w in admin_words):
        detected.append(owasp_db["admin_keywords"])

    # =========== A09 — Logging / Debug exposure ===========
    debug_words = ["debug", "traceback", "stack", ".log"]
    if any(w in body for w in debug_words):
        detected.append(owasp_db["log_traces"])

    return {"issues": detected}

