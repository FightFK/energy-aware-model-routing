"""Resume-safe 9B BF16 profile on RTX 5060 Ti, recording actual placement."""
from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).parents[1]))
import requests
import yaml

from src.inference.ollama_client import OllamaClient
from src.router.residency import loaded_models, unload_models
from src.utils.io import read_jsonl, write_json

ROOT = Path(__file__).parents[1]
RUN_ID = "rtx5060ti_qwen35_9b_20261109"
MODEL = "qwen3.5:9b-bf16"
CONFIG = ROOT / "configs/rtx5060ti_9b_full.yaml"


def stamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def command_output(command: list[str]) -> dict[str, Any]:
    completed = subprocess.run(command, text=True, capture_output=True, check=False)
    return {"command": command, "returncode": completed.returncode,
            "stdout": completed.stdout, "stderr": completed.stderr}


def status(path: Path, state: str, **extra: Any) -> None:
    previous = json.loads(path.read_text()) if path.exists() else {"run_id": RUN_ID}
    if state != "failed":
        previous.pop("error", None)
    previous.update({"state": state, "updated_at": stamp(), **extra})
    write_json(path, previous)


def unload_loaded_models(base_url: str) -> None:
    names = loaded_models(base_url, 60)
    unload_models(base_url, names, 60)
    remaining = loaded_models(base_url, 60)
    if remaining:
        raise RuntimeError(f"expected no resident model before 9B warm-up, found {remaining}")


def placement_details(base_url: str, timeout_s: float) -> list[dict[str, Any]]:
    response = requests.get(base_url.rstrip("/") + "/api/ps", timeout=timeout_s)
    response.raise_for_status()
    return response.json().get("models", [])


def preflight(cfg: dict[str, Any]) -> dict[str, Any]:
    client = OllamaClient(cfg["ollama_url"], MODEL, cfg["timeout_s"])
    client.health()
    client.ensure_model()
    warmup = client.warmup({"temperature": cfg["temperature"], "num_ctx": cfg["num_ctx"],
                            "num_predict": 8, "seed": cfg["seed"]})
    placement = placement_details(cfg["ollama_url"], cfg["timeout_s"])
    selected = [model for model in placement if model.get("name") == MODEL]
    if len(placement) != 1 or len(selected) != 1:
        raise RuntimeError(f"expected only {MODEL} resident after warm-up, found {placement}")
    return {"timestamp": stamp(), "warmup": warmup.raw, "ollama_ps_api": placement,
            "ollama_ps_cli": command_output(["ollama", "ps"]), "model_show": client.show(),
            "nvidia_smi": command_output(["nvidia-smi"]),
            "placement_classification": "full_gpu" if selected[0].get("size_vram") == selected[0].get("size") else "mixed_or_cpu"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", default=RUN_ID)
    args = parser.parse_args()
    if args.run_id != RUN_ID:
        parser.error(f"only {RUN_ID} is supported")
    cfg = yaml.safe_load(CONFIG.read_text())
    manifest = json.loads((ROOT / "data/manifests/queries.json").read_text())
    if len(manifest["queries"]) != 300:
        parser.error("expected immutable 300-query profiling manifest")
    run_dir = ROOT / "results/gpu_refresh" / RUN_ID
    run_dir.mkdir(parents=True, exist_ok=True)
    status_path = run_dir / "status.json"
    raw_path = ROOT / "results/raw" / f"{RUN_ID}.jsonl"
    rows = read_jsonl(raw_path)
    if len(rows) > 900 or any(row.get("model") != MODEL for row in rows):
        parser.error("existing checkpoint does not match the 9B run")
    if not (run_dir / "metadata.json").exists():
        write_json(run_dir / "metadata.json", {
            "run_id": RUN_ID, "created_at": stamp(), "purpose": "repeat original 300-query x 3-repetition profile for 9B BF16 on RTX 5060 Ti",
            "manifest_checksum": manifest["checksum"], "config": cfg,
            "host": platform.platform(), "energy_scope": "CPU system package RAPL and whole NVIDIA GPU; RAM unavailable; not process energy",
            "placement_requirement": "record actual CPU/GPU placement; do not label device energy as process energy",
        })
    status(status_path, "running", completed_records=len(rows), planned_records=900)
    try:
        if len(rows) < 900:
            unload_loaded_models(cfg["ollama_url"])
            preflight_info = preflight(cfg)
            write_json(run_dir / "preflight.json", preflight_info)
            subprocess.run([sys.executable, str(ROOT / "scripts/run_experiment.py"),
                            "--config", str(CONFIG), "--manifest", str(ROOT / "data/manifests/queries.json"),
                            "--run-id", RUN_ID], cwd=ROOT, check=True)
        rows = read_jsonl(raw_path)
        if len(rows) != 900 or any(row.get("error") for row in rows):
            raise RuntimeError(f"incomplete or failed 9B phase: {len(rows)} records")
        evaluated = ROOT / "results/evaluations" / RUN_ID / "evaluated_fixed.jsonl"
        subprocess.run([sys.executable, str(ROOT / "scripts/evaluate_results.py"), str(raw_path),
                        "--output", str(evaluated)], cwd=ROOT, check=True)
        subprocess.run([sys.executable, str(ROOT / "scripts/generate_report.py"), str(raw_path)], cwd=ROOT, check=True)
        status(status_path, "complete", completed_records=900)
        (run_dir / "completed.marker").write_text("complete\n")
    except Exception as exc:
        status(status_path, "failed", error=repr(exc))
        raise


if __name__ == "__main__":
    main()
