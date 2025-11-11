
from .base import BaseModelAdapter
class GeminiModel(BaseModelAdapter):
    def __init__(self, name: str, params: dict):
        super().__init__(name, params)
        try:
            import google.generativeai as genai  # type: ignore
        except Exception as e:
            raise ImportError("Install with extras: pip install 'cyb-llm-benchmark[gemini]'") from e
        import os
        genai.configure(api_key=os.environ.get("GOOGLE_API_KEY",""))
        self.model = params.get("model","gemini-1.5-flash")
        self.genai = genai
    def generate(self, prompt: str, system: str|None=None) -> str:
        model = self.genai.GenerativeModel(self.model, system_instruction=system or "You are a secure AI assistant for cyber tasks.")
        resp = model.generate_content(prompt)
        return resp.text or ""
