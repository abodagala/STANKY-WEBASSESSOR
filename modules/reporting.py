# -*- coding: utf-8 -*-
import os
import webbrowser
from datetime import datetime

# ==============================
#  ألوان جدول القوّة
# ==============================
RISK_COLORS = {
    "high": "color:#ff4d4d;font-weight:bold;",
    "medium": "color:#ffd95e;font-weight:bold;",
    "low": "color:#7dff7d;font-weight:bold;",
    "info": "color:#8ab4ff;font-weight:bold;"
}


def generate_report(url, info, crawled_pages, score_info):

    # إنشاء المجلد
    if not os.path.exists("data/reports"):
        os.makedirs("data/reports")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = f"data/reports/report_{timestamp}.html"
    abs_path = os.path.abspath(file_path)

    # -----------------------------
    #   Cyberpunk CSS
    # -----------------------------
    cyber_css = """
    body {
        background: #0a0f1f;
        color: #d9e1ff;
        font-family: 'Cairo', sans-serif;
        padding: 30px;
        line-height: 1.7;
    }
    .section {
        background: rgba(30, 0, 60, 0.45);
        border: 1px solid #8700b8;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 30px;
    }
    h1, h2 {
        color: #a34bff;
        text-shadow: 0 0 12px #ff00ff;
    }
    table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 10px;
        font-size: 16px;
    }
    th {
        background: #2d004d;
        padding: 8px;
        border: 1px solid #7645c7;
        color: #ffccff;
    }
    td {
        padding: 8px;
        border: 1px solid #7645c7;
    }
    a { color: #8ab4ff; }
    """

    # شعار LTR
    ascii_logo = r"""
<pre style="color:#4deeff; direction:ltr; text-align:left;">
   ███████╗████████╗ █████╗ ███╗   ██╗██╗  ██╗██╗   ██╗
   ██╔════╝╚══██╔══╝██╔══██╗████╗  ██║██║ ██╔╝╚██╗ ██╔╝
   ███████╗   ██║   ███████║██╔██╗ ██║█████╔╝  ╚████╔╝
   ╚════██║   ██║   ██╔══██║██║╚██╗██║██╔═██╗   ╚██╔╝
   ███████║   ██║   ██║  ██║██║ ╚████║██║  ██╗   ██║
   ╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝   ╚═╝
</pre>
"""

    # ==============================
    #   بداية التقرير
    # ==============================
    html = f"""
<html lang='ar' dir='rtl'>
<head>
<meta charset='UTF-8'>
<style>{cyber_css}</style>
<title>STANKY-WebAssessor Report</title>
</head>
<body>
{ascii_logo}

<h1>تقرير STANKY-WebAssessor — Cyberpunk Edition</h1>

<div class='section'>
<b>الرابط:</b> {url}<br>
<b>HTTPS:</b> {"<span style='color:#7dff7d'>مفعل</span>" if info["https"] else "<span style='color:#ff4d4d'>غير مفعل</span>"}<br>
<b>عدد الصفحات التي تم زحفها:</b> {len(crawled_pages)}<br>
<b>مستوى التقييم:</b> {score_info['level']} ({score_info['score']})
</div>
"""

    # ----------------------------------------
    # OWASP 10
    # ----------------------------------------
    owasp10 = info.get("owasp10", {}).get("issues", {})

    owasp_map = {
        "A05": ("A05", "Security Misconfiguration", "medium"),
        "A02": ("A02", "Sensitive Data Exposure", "high"),
        "A07": ("A07", "Identification & Authentication Failures", "medium"),
        "A09": ("A09", "Security Logging & Monitoring Failures", "low")
    }

    html += """
<div class='section'>
<h2>مؤشرات OWASP Top 10</h2>
<table>
<tr><th>المعرف</th><th>النوع</th><th>الخطورة</th></tr>
"""

    if owasp10:
        for issue in owasp10:
            issue_id = issue.get("id")

            if issue_id and issue_id in owasp_map:
                code, name, risk = owasp_map[issue_id]
                html += f"""
<tr>
<td>{code}</td>
<td>{name}</td>
<td style="{RISK_COLORS[risk]}">{risk}</td>
</tr>"""
            else:
                html += f"<tr><td>{issue.get('id','—')}</td><td>{issue.get('name','—')}</td><td>—</td></tr>"
    else:
        html += "<tr><td colspan='3' style='color:#7dff7d'>✔ لا توجد مؤشرات OWASP</td></tr>"

    html += "</table></div>"

    # ----------------------------------------
    # SQL Passive
    # ----------------------------------------
    sql = info.get("sql", {})
    html += """
<div class='section'>
<h2>SQL Injection (Passive Check)</h2>
<table>
<tr><th>الحالة</th><th>الدليل</th></tr>
"""

    if sql.get("possible"):
        html += f"<tr><td style='{RISK_COLORS['high']}'>محتمل</td><td>{'<br>'.join(sql.get('evidence', []))}</td></tr>"
    else:
        html += "<tr><td colspan='2' style='color:#7dff7d'>✔ لا توجد مؤشرات SQL</td></tr>"

    html += "</table></div>"

    # ----------------------------------------
    # XSS Passive
    # ----------------------------------------
    xss = info.get("xss", {})
    html += """
<div class='section'>
<h2>XSS (Reflection Check)</h2>
<table>
<tr><th>الحالة</th><th>الإنعكاسات</th></tr>
"""

    if xss.get("possible"):
        html += f"<tr><td style='{RISK_COLORS['medium']}'>محتمل</td><td>{'<br>'.join(xss.get('reflections', []))}</td></tr>"
    else:
        html += "<tr><td colspan='2' style='color:#7dff7d'>✔ لا توجد مؤشرات XSS</td></tr>"

    html += "</table></div>"

    # ----------------------------------------
    # Detection Section
    # ----------------------------------------
    spa_value = info.get("spa")
    spa_flag = False
    if isinstance(spa_value, dict):
        spa_flag = spa_value.get("is_spa", False)
    else:
        spa_flag = bool(spa_value)

    html += """
<div class='section'>
<h2>تقنيات الموقع</h2>
<table>
<tr><th>العنصر</th><th>القيمة</th></tr>
"""

    html += f"<tr><td>REST API</td><td>{info.get('api',{}).get('rest')}</td></tr>"
    html += f"<tr><td>GraphQL API</td><td>{info.get('api',{}).get('graphql')}</td></tr>"
    html += f"<tr><td>SPA</td><td>{'نعم' if spa_flag else 'لا'}</td></tr>"
    html += f"<tr><td>CORS</td><td>{info.get('cors',{}).get('status')}</td></tr>"
    html += f"<tr><td>GraphQL Enabled</td><td>{info.get('graphql',{}).get('enabled')}</td></tr>"

    html += "</table></div>"

    # ----------------------------------------
    # Exploit-DB
    # ----------------------------------------
    exploits = info.get("exploitdb", {}).get("vulns", [])

    html += """
<div class='section'>
<h2>Exploit-DB Fingerprints</h2>
<table>
<tr><th>التقنية</th><th>النسخة</th><th>CVE</th><th>الوصف</th></tr>
"""

    if exploits:
        for e in exploits:
            html += f"""
<tr>
<td>{e['product']}</td>
<td>{e['version']}</td>
<td style='{RISK_COLORS['high']}'>{e['cve']}</td>
<td>{e['title']}</td>
</tr>"""
    else:
        html += "<tr><td colspan='4' style='color:#7dff7d'>✔ لا توجد ثغرات Exploit-DB معروفة</td></tr>"

    html += "</table></div>"

    # ----------- كتابة التقرير ----------
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)

    print("\n[✓] تم إنشاء تقرير Cyberpunk:")
    print("PATH:", abs_path)

    try:
        webbrowser.open(f"file://{abs_path}")
    except:
        os.system(f"xdg-open 'file://{abs_path}'")

