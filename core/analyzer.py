# -*- coding: utf-8 -*-

import requests

from modules.sql_passive import analyze_sql_passive
from modules.xss_passive import analyze_xss_passive
from modules.owasp10 import analyze_owasp10
from modules.exploitdb_check import check_exploitdb

try:
    from modules.spa_detector import detect_spa
except:
    def detect_spa(resp): return {"is_spa": False}

try:
    from modules.api_detection import detect_apis
except:
    def detect_apis(resp): return {"rest": False, "graphql": False}

try:
    from modules.cors_analyzer import analyze_cors
except:
    def analyze_cors(resp): return {"status": "unknown"}

try:
    from modules.graphql_analyzer import detect_graphql
except:
    def detect_graphql(resp): return {"enabled": False}

try:
    from core.debug_logger import debug
except:
    def debug(*msg): print("[DEBUG]", *msg)


def analyze_url(url):
    debug("Starting analysis for:", url)

    info = {
        "https": False,
        "headers": [],
        "tech": {},
        "api": {"rest": False, "graphql": False},
        "spa": {"is_spa": False},
        "cors": {"status": "unknown"},
        "graphql": {"enabled": False},
        "sql": {"possible": False, "evidence": []},
        "xss": {"possible": False, "reflections": []},
        "owasp10": {"issues": []},
        "exploitdb": {"issues": []}
    }

    try:
        resp = requests.get(url, timeout=10, allow_redirects=True)
    except Exception as e:
        debug("ERROR: Request failed:", e)
        return None, info

    debug("HTTP Status:", resp.status_code)
    debug("Response length:", len(resp.text))

    # HTTPS
    info["https"] = url.startswith("https")

    # Passive Checks
    info["sql"] = analyze_sql_passive(resp)
    debug("SQL Passive:", info["sql"])

    info["xss"] = analyze_xss_passive(resp)
    debug("XSS Passive:", info["xss"])

    info["owasp10"] = analyze_owasp10(resp)
    debug("OWASP10:", info["owasp10"])

    info["api"] = detect_apis(resp)
    debug("API:", info["api"])

    info["spa"] = detect_spa(resp)
    debug("SPA:", info["spa"])

    info["cors"] = analyze_cors(resp)
    debug("CORS:", info["cors"])

    info["graphql"] = detect_graphql(resp)
    debug("GraphQL:", info["graphql"])

    # ExploitDB
    info["tech"]["server"] = resp.headers.get("Server", "")
    info["tech"]["x_powered_by"] = resp.headers.get("X-Powered-By", "")
    info["exploitdb"] = check_exploitdb(info["tech"])
    debug("ExploitDB:", info["exploitdb"])

    debug("Analysis done.")
    return resp, info

