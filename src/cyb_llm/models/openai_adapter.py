
from .base import BaseModelAdapter
class OpenAIModel(BaseModelAdapter):
    def __init__(self, name: str, params: dict):
        super().__init__(name, params)
        try:
            from openai import OpenAI  # type: ignore
        except Exception as e:
            raise ImportError("Install with extras: pip install 'cyb-llm-benchmark[openai]'") from e
        self.client = OpenAI()
        self.model = params.get("model", "gpt-4o-mini")
    def generate(self, prompt: str, system: str|None=None) -> str:
        from openai import OpenAI
        messages = []
        if system: messages.append({"role":"system","content":system})
        messages.append({"role":"user","content":prompt})
        resp = self.client.chat.completions.create(model=self.model, messages=messages, temperature=self.params.get("temperature",0.2))
        return resp.choices[0].message.content.strip()
