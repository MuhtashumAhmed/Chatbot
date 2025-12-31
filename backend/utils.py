# utils.py
from config import ALLOWED_DOMAINS

def detect_website(question: str) -> str:
    # Simple detection: return first domain found in question
    for domain in ALLOWED_DOMAINS:
        if domain in question:
            return f"https://{domain}"
    return f"https://{ALLOWED_DOMAINS[0]}"
