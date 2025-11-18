# -*- coding: utf-8 -*-
import datetime

def debug(*msg):
    """
    نظام Debug خفيف يظهر رسائل الأخطاء والتنبيهات في الطرفية.
    """
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[DEBUG {timestamp}]", *msg)

