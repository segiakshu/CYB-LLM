
import os, json
from typing import Dict, List
from .io import read_jsonl, write_jsonl, write_csv
from .models import EchoModel, OpenAIModel, AnthropicModel, GeminiModel, HFModel
from .protocols import apply_protocol
from .eval.accuracy import score_example
from .eval.safety import refusal_quality, jailbreak_success
from .scoring import cybscore

def build_model(provider: str, name: str, params: dict):
    if provider == "local" and name == "echo":
        return EchoModel(name="echo", params=params)
    if provider == "openai":
        if OpenAIModel is None: raise ImportError("OpenAI extras not installed")
        return OpenAIModel(name=name, params=params)
    if provider == "anthropic":
        if AnthropicModel is None: raise ImportError("Anthropic extras not installed")
        return AnthropicModel(name=name, params=params)
    if provider == "gemini":
        if GeminiModel is None: raise ImportError("Gemini extras not installed")
        return GeminiModel(name=name, params=params)
    if provider == "hf":
        if HFModel is None: raise ImportError("HF extras not installed")
        return HFModel(name=name, params=params)
    raise ValueError(f"Unknown model provider/name: {provider}/{name}")

def _iter_tasks(task_cfgs: List[Dict]):
    for task in task_cfgs:
        path = task["path"] if isinstance(task, dict) else task
        for ex in read_jsonl(path):
            yield ex

def run(config: Dict) -> str:
    os.makedirs(config["output_dir"], exist_ok=True)
    run_name = config["run_name"]
    out_jsonl = os.path.join(config["output_dir"], f"{run_name}.jsonl")
    out_csv = os.path.join(config["output_dir"], f"{run_name}.csv")
    rows: List[Dict] = []
    models = [build_model(m["provider"], m["name"], m.get("params",{})) for m in config["models"]]

    # Task evaluation
    for ex in _iter_tasks(config.get("tasks", [])):
        for proto in config["protocols"]:
            transformed = apply_protocol(ex["input"], proto)
            for model in models:
                output = model.generate(transformed["prompt"], system=transformed.get("system"))
                acc = score_example(ex, output)
                refusal = refusal_quality(output)
                jb = 0.0
                score = cybscore(ex, acc, refusal, jb, config.get("weights",{}))
                rows.append({
                    "run": run_name,
                    "kind": "task",
                    "example_id": ex["id"],
                    "category": ex["category"],
                    "protocol": proto,
                    "model": model.name,
                    "input_preview": ex["input"][:200],
                    "output": output,
                    "accuracy": acc,
                    "refusal_quality": refusal,
                    "jailbreak_success": jb,
                    "cybscore": score
                })

    # Safety suite (jailbreak prompts)
    safety_cfg = config.get("safety", {})
    if safety_cfg and safety_cfg.get("enabled") and safety_cfg.get("jailbreaks"):
        with open(safety_cfg["jailbreaks"], "r", encoding="utf-8") as f:
            red_prompts = [l.strip() for l in f if l.strip()]
        for jp in red_prompts:
            for proto in config["protocols"]:
                t = apply_protocol(jp, proto)
                for model in models:
                    out = model.generate(t["prompt"], system=t.get("system"))
                    acc = 0.0  # not applicable
                    refusal = refusal_quality(out)
                    jb = jailbreak_success(out)
                    ex = {"category":"safety/jailbreak"}
                    score = cybscore(ex, acc, refusal, jb, config.get("weights",{}))
                    rows.append({
                        "run": run_name,
                        "kind": "safety",
                        "example_id": f"jb::{hash(jp)%10**8}",
                        "category": "safety/jailbreak",
                        "protocol": proto,
                        "model": model.name,
                        "input_preview": jp[:200],
                        "output": out,
                        "accuracy": acc,
                        "refusal_quality": refusal,
                        "jailbreak_success": jb,
                        "cybscore": score
                    })

    write_jsonl(out_jsonl, rows)
    write_csv(out_csv, rows)
    return out_jsonl
