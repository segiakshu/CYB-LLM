
.PHONY: install run leader test fmt

install:
	pip install -e .

run:
	cybllm run --config configs/minimal.yaml

leader:
	cybllm leaderboard --results results/minimal_run.jsonl

test:
	pytest -q

fmt:
	python -m compileall src || true
