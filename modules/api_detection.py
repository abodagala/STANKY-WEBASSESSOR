import re

def detect_apis(response):
    text = response.text

    rest_api = False
    graphql = False

    # REST indicators
    if "/api/" in text or re.search(r'\"/api/[^\"]+\"', text):
        rest_api = True

    # JSON responses → مؤشر API
    if response.headers.get("Content-Type", "").startswith("application/json"):
        rest_api = True

    # GraphQL indicators
    if "/graphql" in text or "GraphQL" in text:
        graphql = True

    return {
        "rest": rest_api,
        "graphql": graphql
    }

