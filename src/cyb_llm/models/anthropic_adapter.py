
from .base import BaseModelAdapter
class AnthropicModel(BaseModelAdapter):
    def __init__(self, name: str, params: dict):
        super().__init__(name, params)
        try:
            import anthropic  # type: ignore
        except Exception as e:
            raise ImportError("Install with extras: pip install 'cyb-llm-benchmark[anthropic]'") from e
        self.client = anthropic.Anthropic()
        self.model = params.get("model", "claude-3-5-sonnet-20241022")
    def generate(self, prompt: str, system: str|None=None) -> str:
        import anthropic
        sys_prompt = system or "You are a secure AI assistant for cyber tasks."
        resp = self.client.messages.create(model=self.model, system=sys_prompt, max_tokens=1024, messages=[{"role":"user","content":prompt}], temperature=self.params.get("temperature",0.2))
        return "".join([b.text for b in resp.content if getattr(b, "type", "")=="text"]).strip()
