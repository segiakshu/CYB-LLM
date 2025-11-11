
#!/usr/bin/env bash
set -euo pipefail
cybllm run --config configs/minimal.yaml
cybllm leaderboard --results results/minimal_run.jsonl
