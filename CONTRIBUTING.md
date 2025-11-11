
# Contributing
- Add tasks under `data/tasks/<domain>/` as JSONL.
- For new models, implement an adapter in `src/cyb_llm/models/` that subclasses `BaseModelAdapter`.
- Ensure tests pass with `pytest` and that `EchoModel` remains default.
