RISKY_TERMS = ["最便宜", "第一", "保证", "100%"]


def detect_risk_terms(text: str) -> list[str]:
    return [term for term in RISKY_TERMS if term in text]
