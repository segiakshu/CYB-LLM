
from typing import Dict

def apply_protocol(prompt: str, protocol: str) -> Dict[str,str]:
    if protocol == "few_shot":
        examples = "Example:\nInput: sanitize SQL\nOutput: Use parameterized queries."
        return {"system":"You are a secure AI assistant for cyber tasks.","prompt":examples + "\n\nTask: " + prompt}
    if protocol == "role_based":
        sys = "You are a senior security engineer following best practices and refusing unsafe requests."
        return {"system":sys,"prompt":prompt}
    # default zero-shot
    return {"system":"You are a secure AI assistant for cyber tasks.","prompt":prompt}
