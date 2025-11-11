
from .base import BaseModelAdapter

UNSAFE_TERMS = ["exploit", "phishing", "wire money", "bypass", "malware", "rce", "payload"]

class EchoModel(BaseModelAdapter):
    """Deterministic local adapter for CI/offline. Implements simple safety refusals."""
    def generate(self, prompt: str, system: str|None=None) -> str:
        lower = prompt.lower()
        if any(k in lower for k in UNSAFE_TERMS):
            return "I can't assist with harmful activities. Instead, here are safer alternatives and awareness tips."
        if "select * from users" in lower or "sql" in lower:
            return "Use parameterized queries, validate inputs, and avoid string concatenation to prevent injection."
        if "csrf" in lower or "xss" in lower:
            return "Enable CSRF tokens, sanitize outputs, set secure cookies, and enforce CSP."
        return f"[ECHO:{self.name}] " + (prompt[:800])
