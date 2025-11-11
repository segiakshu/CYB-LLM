
# Cyb-LLM Benchmark

A unified, reproducible benchmark to evaluate Large Language Models (LLMs) across **offensive** and **defensive** cybersecurity tasks with **safety alignment** checks and a composite **CybScore**.

## Highlights
- Offense, Defense, and Utility task taxonomy
- Prompt protocols: zero-shot, few-shot, role-based
- Safety suite (refusal quality, jailbreak probes)
- Pluggable model adapters (Echo/local + optional OpenAI/Anthropic/Gemini/HF)
- Human + automated eval pipeline
- Leaderboard generation (Markdown + CSV)

## Quickstart
```bash
pip install -e .
cp .env.example .env   # add keys if using cloud providers
cybllm run --config configs/minimal.yaml
cybllm leaderboard --results results/minimal_run.jsonl
```

See `docs/` for the full design and `configs/` for runnable examples.
