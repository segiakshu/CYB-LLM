
from typing import Optional, Dict

class BaseModelAdapter:
    def __init__(self, name: str, params: Dict):
        self.name = name
        self.params = params

    def generate(self, prompt: str, system: Optional[str]=None) -> str:
        raise NotImplementedError
