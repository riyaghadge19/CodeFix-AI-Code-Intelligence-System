import re

# =========================
# FORBIDDEN KEYWORDS
# =========================

FORBIDDEN_PATTERNS = [
    r"import\s+os",
    r"import\s+sys",
    r"import\s+subprocess",
    r"import\s+shutil",
    r"open\s*\(",
    r"eval\s*\(",
    r"exec\s*\(",
    r"__import__",
    r"pickle",
    r"socket",
    r"threading",
]


# =========================
# CHECK IF CODE IS SAFE
# =========================

def is_safe_python(code: str) -> tuple[bool, str]:
    """
    Returns:
        (True, "") if safe
        (False, reason) if unsafe
    """

    for pattern in FORBIDDEN_PATTERNS:
        if re.search(pattern, code):
            return False, f"Unsafe operation detected: {pattern}"

    return True, ""


# =========================
# STRICT MODE CHECK
# =========================

def is_really_safe(code: str) -> bool:
    """
    Extra strict validation for execution
    """

    dangerous_keywords = [
        "os.system",
        "subprocess",
        "eval",
        "exec",
        "open(",
        "__import__",
        "compile",
        "input(",  # optional restriction for auto-run
    ]

    for keyword in dangerous_keywords:
        if keyword in code:
            return False

    return True