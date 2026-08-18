import time
import re
from typing import Tuple, List


# =========================
# LANGUAGE NORMALIZATION
# =========================

def normalize_language(lang: str) -> str:
    lang = lang.lower().strip()

    if lang in ["py", "python3", "python"]:
        return "python"
    elif lang in ["java"]:
        return "java"
    elif lang in ["js", "javascript"]:
        return "javascript"
    else:
        return "unknown"


# =========================
# EXECUTION TIMER
# =========================

class Timer:
    def __init__(self):
        self.start_time = None
        self.end_time = None

    def start(self):
        self.start_time = time.time()

    def stop(self) -> str:
        self.end_time = time.time()
        return f"{round(self.end_time - self.start_time, 4)} sec"


# =========================
# CODE CLEANING
# =========================

def clean_code(code: str) -> str:
    """
    Removes extra spaces, fixes formatting issues (light cleanup only)
    """
    code = code.replace("\r\n", "\n")
    code = re.sub(r'\n\s*\n', '\n', code)  # remove multiple blank lines
    return code.strip()


# =========================
# BASIC SCORE CALCULATOR
# =========================

def calculate_score(total_issues: int, base: float = 10.0) -> float:
    """
    Simple scoring system:
    More issues → lower score
    """
    score = base - (total_issues * 0.5)
    return round(max(score, 0), 2)


# =========================
# REPORT FORMATTER
# =========================

def format_report(title: str, sections: List[str]) -> str:
    """
    Converts structured analysis into readable report
    """
    report = []
    report.append(f"{title}")
    report.append("─" * 30)

    for section in sections:
        report.append(section)

    return "\n".join(report)


# =========================
# SIMPLE LINE COUNTER
# =========================

def count_lines(code: str) -> int:
    return len(code.split("\n"))


# =========================
# INDENT DETECTOR (PYTHON HELPER)
# =========================

def detect_indentation(code: str) -> bool:
    """
    Basic check for mixed indentation
    """
    lines = code.split("\n")
    has_tabs = any("\t" in line for line in lines)
    has_spaces = any(line.startswith(" ") for line in lines)

    return not (has_tabs and has_spaces)