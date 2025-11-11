
import json, yaml, typer
from rich import print
from .runner import run as run_bench
from .leaderboard import build_leaderboard

app = typer.Typer(help="Cyb-LLM Benchmark CLI")

@app.command()
def run(config: str):
    """Run a benchmark based on a YAML config."""
    with open(config, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    out = run_bench(cfg)
    print(f"[green]Saved results:[/green] {out}")

@app.command()
def leaderboard(results: str, out_md: str="leaderboard/README.md"):
    md = build_leaderboard(results, out_md)
    print(f"[green]Leaderboard written to[/green] {md}")
