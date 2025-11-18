import requests
from core.utils import safe_print, Color

HEADERS = {
    "User-Agent": "STANKY-WebAssessor/1.0 (Legal-Testing)"
}

DEFAULT_TIMEOUT = 8

def fetch(url, method="GET", session=None):
    sess = session or requests.Session()

    try:
        response = sess.request(method, url, headers=HEADERS, timeout=DEFAULT_TIMEOUT, verify=True)
        return response

    except requests.exceptions.SSLError:
        safe_print(f"[!] SSL Issue في: {url} — إعادة المحاولة بدون verify", Color.YELLOW)
        try:
            response = sess.request(method, url, headers=HEADERS, timeout=DEFAULT_TIMEOUT, verify=False)
            return response
        except:
            return None

    except Exception as e:
        safe_print(f"[!] فشل الوصول إلى {url} — {e}", Color.RED)
        return None

