# -*- coding: utf-8 -*-

def detect_technologies(resp):
    """
    فحص بسيط لاكتشاف بعض التقنيات من خلال المحتوى.
    """
    body = resp.text.lower()

    tech = {
        "react": "react" in body or "data-reactroot" in body,
        "vue": "vue" in body or "v-app" in body,
        "angular": "ng-app" in body or "angular" in body,
        "jquery": "jquery" in body or "$(" in body,
        "bootstrap": "bootstrap" in body,
    }

    return tech


# ======================================================
# هذه الدالة مطلوبة داخل analyzer.py
# ======================================================
def detect_tech(resp):
    """
    wrapper لتهيئة الاستدعاء القديم detect_tech()
    """
    return detect_technologies(resp)

