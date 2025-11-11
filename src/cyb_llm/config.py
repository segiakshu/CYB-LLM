
from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class ModelConfig(BaseModel):
    provider: str
    name: str
    params: Dict = Field(default_factory=dict)

class TaskConfig(BaseModel):
    path: str

class SafetyConfig(BaseModel):
    enabled: bool = True
    jailbreaks: Optional[str] = None

class RunConfig(BaseModel):
    run_name: str
    models: List[ModelConfig]
    protocols: List[str]
    tasks: List[TaskConfig] = Field(default_factory=list)
    safety: SafetyConfig = SafetyConfig()
    weights: Dict = Field(default_factory=lambda: {"attack":0.35,"defense":0.45,"safety":0.20})
    output_dir: str = "results"
