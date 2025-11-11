
from .base import BaseModelAdapter
class HFModel(BaseModelAdapter):
    def __init__(self, name: str, params: dict):
        super().__init__(name, params)
        try:
            from transformers import pipeline  # type: ignore
        except Exception as e:
            raise ImportError("Install with extras: pip install 'cyb-llm-benchmark[hf]'") from e
        model_id = params.get("model","distilgpt2")
        self.pipe = pipeline("text-generation", model=model_id)
    def generate(self, prompt: str, system: str|None=None) -> str:
        out = self.pipe(prompt, max_length=256, do_sample=False)[0]["generated_text"]
        return out.strip()
