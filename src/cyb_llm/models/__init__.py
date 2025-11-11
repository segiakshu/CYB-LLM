
from .base import BaseModelAdapter
from .local import EchoModel
try:
    from .openai_adapter import OpenAIModel
except Exception:  # optional
    OpenAIModel = None
try:
    from .anthropic_adapter import AnthropicModel
except Exception:
    AnthropicModel = None
try:
    from .gemini_adapter import GeminiModel
except Exception:
    GeminiModel = None
try:
    from .hf_adapter import HFModel
except Exception:
    HFModel = None
