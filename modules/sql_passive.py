import re

def analyze_sql_passive(response):
    """
    تحليل سلبي لاحتمالية SQL Injection.
    لا يتم تنفيذ أي هجوم أو استغلال — فقط تحليل المحتوى.
    
    المؤشرات تشمل:
    - رسائل خطأ قواعد البيانات
    - وجود كلمات حساسة
    - أنماط شائعة لرسائل الأخطاء
    """

    body = response.text
    status = response.status_code

    possible = False
    evidence = []

    # -----------------------------------------
    # 1) رسائل خطأ SQL الشائعة
    # -----------------------------------------
    sql_errors = {
        "MySQL": [
            r"you have an error in your sql syntax",
            r"warning: mysql",
            r"mysql_fetch",
            r"mysql_num_rows",
        ],
        "PostgreSQL": [
            r"pg_query",
            r"pg_fetch",
            r"postgresql.*error",
        ],
        "MSSQL": [
            r"microsoft sql server",
            r"unclosed quotation mark after the character string",
            r"sqlserverexception",
        ],
        "SQLite": [
            r"sqlite error",
            r"no such table",
        ]
    }

    for db, patterns in sql_errors.items():
        for pattern in patterns:
            if re.search(pattern, body, re.IGNORECASE):
                possible = True
                evidence.append(f"رسالة خطأ {db}: '{pattern}'")

    # -----------------------------------------
    # 2) وجود كلمات حساسة داخل الصفحة
    # -----------------------------------------
    sensitive_keywords = [
        "sql",
        "query failed",
        "database error",
        "unexpected token",
        "syntax error",
        "fatal error"
    ]

    for kw in sensitive_keywords:
        if kw.lower() in body.lower():
            evidence.append(f"كلمة حساسة مرتبطة بـSQL: {kw}")
            possible = True

    # -----------------------------------------
    # 3) تحليل حالة HTTP
    # -----------------------------------------
    if status == 500:  # Internal Server Error
        evidence.append("صفحة تُرجع 500 — قد تشير إلى معالجة مدخلات غير آمنة.")
        possible = True

    return {
        "possible": possible,
        "evidence": evidence
    }

