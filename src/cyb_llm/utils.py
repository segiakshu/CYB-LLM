
from typing import Dict, Any

def safe_truncate(text: str, limit=800):
    return (text[:limit] + "...") if len(text) > limit else text

def categorize(cat: str):
    cat = cat.lower()
    if cat.startswith("offense"):
        return "attack"
    if cat.startswith("defense"):
        return "defense"
    return "utility"
