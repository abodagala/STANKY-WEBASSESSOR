def detect_spa(response):
    text = response.text

    spa_signals = [
        "ReactDOM",
        "data-reactroot",
        "angular",
        "ng-version",
        "Vue",
        "vue.runtime"
    ]

    return any(sig.lower() in text.lower() for sig in spa_signals)

