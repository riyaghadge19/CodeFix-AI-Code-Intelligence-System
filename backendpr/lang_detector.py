import re


# =========================
# MAIN DETECTOR FUNCTION
# =========================

def detect_language(code: str) -> str:
    """
    Detects Python, Java, or JavaScript based on syntax patterns
    """

    code_lower = code.lower()

    # =========================
    # PYTHON DETECTION
    # =========================
    python_signals = [
        r"def\s+\w+\(",
        r"import\s+\w+",
        r"print\(",
        r"self",
        r"elif",
        r"except\s+\w+:",
        r"^\s*for\s+\w+\s+in",
    ]

    python_score = sum(
        1 for pattern in python_signals
        if re.search(pattern, code_lower, re.MULTILINE)
    )

    # =========================
    # JAVA DETECTION
    # =========================
    java_signals = [
        r"public\s+class",
        r"public\s+static\s+void\s+main",
        r"system\.out\.println",
        r"import\s+java\.",
        r"new\s+\w+\(",
        r"private\s+\w+",
    ]

    java_score = sum(
        1 for pattern in java_signals
        if re.search(pattern, code_lower)
    )

    # =========================
    # JAVASCRIPT DETECTION
    # =========================
    js_signals = [
        r"console\.log",
        r"function\s+\w+",
        r"\blet\s+\w+",
        r"\bconst\s+\w+",
        r"=>",
        r"document\.",
    ]

    js_score = sum(
        1 for pattern in js_signals
        if re.search(pattern, code_lower)
    )

    # =========================
    # FINAL DECISION
    # =========================

    scores = {
        "python": python_score,
        "java": java_score,
        "javascript": js_score
    }

    best_lang = max(scores, key=scores.get)
    best_score = scores[best_lang]

    # safety fallback
    if best_score == 0:
        return "unknown"

    return best_lang