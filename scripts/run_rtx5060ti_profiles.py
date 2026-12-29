"""Resume-safe 0.8B -> 2B -> 4B steady-state profiles on RTX 5060 Ti."""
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
from src.utils.io import read_jsonl, sha256, write_json

ROOT = Path(__file__).parents[1]
RUN_ID = "rtx5060ti_profiles_20261030"
PHASES = (
    ("08b", "qwen3.5:0.8b-bf16", ROOT / "configs/rtx5060ti_08b_full.yaml",
     "rtx5060ti_qwen35_08b_20261030"),
    ("2b", "qwen3.5:2b-bf16", ROOT / "configs/rtx5060ti_2b_full.yaml",
     "rtx5060ti_qwen35_2b_20261030"),
    ("4b", "qwen3.5:4b-bf16", ROOT / "configs/rtx5060ti_4b_full.yaml",
     "rtx5060ti_qwen35_4b_20261030"),
)


def stamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def command_output(command: list[str]) -> dict[str, Any]:
    completed = subprocess.run(command, text=True, capture_output=True, check=False)
    return {"command": command, "returncode": completed.returncode,
            "stdout": completed.stdout, "stderr": completed.stderr}


def hardware_snapshot() -> dict[str, Any]:
    return {"timestamp": stamp(), "platform": platform.platform(),
            "uname": command_output(["uname", "-a"]),
            "lscpu": command_output(["lscpu"]),
            "free_h": command_output(["free", "-h"]),
            "nvidia_smi": command_output(["nvidia-smi"]),
            "nvidia_smi_query": command_output([
                "nvidia-smi", "--query-gpu=name,uuid,driver_version,memory.total,power.limit",
                "--format=csv,noheader,nounits"]),
            "ollama_version": command_output(["ollama", "--version"]),
            "ollama_api_version": requests.get("http://127.0.0.1:11434/api/version", timeout=20).json(),
        }


def loaded_models(base_url: str) -> list[dict[str, Any]]:
    response = requests.get(base_url.rstrip("/") + "/api/ps", timeout=30)
    response.raise_for_status()
    return response.json().get("models", [])


def unload_all_router_models(base_url: str) -> None:
    for model in loaded_models(base_url):
        name = model.get("name")
        if name in {phase[1] for phase in PHASES}:
            response = requests.post(base_url.rstrip("/") + "/api/generate",
                                     json={"model": name, "keep_alive": 0, "stream": False}, timeout=60)
            response.raise_for_status()
    remaining = loaded_models(base_url)
    managed = {phase[1] for phase in PHASES}
    if any(model.get("name") in managed for model in remaining):
        raise RuntimeError(f"unable to unload all profile models: {remaining}")


def warm_and_verify(config_path: Path, expected_model: str) -> dict[str, Any]:
    cfg = yaml.safe_load(config_path.read_text())
    client = OllamaClient(cfg["ollama_url"], expected_model, cfg["timeout_s"])
    client.health()
    client.ensure_model()
    warmup = client.warmup({"temperature": cfg["temperature"], "num_ctx": cfg["num_ctx"],
                            "num_predict": 8, "seed": cfg["seed"]})
    models = loaded_models(cfg["ollama_url"])
    matching = [model for model in models if model.get("name") == expected_model]
    if len(models) != 1 or len(matching) != 1:
        raise RuntimeError(f"expected one loaded model {expected_model}, found {models}")
    # Ollama reports GPU residency numerically in API responses. Equality avoids
    # labeling a CPU/GPU split model as a full-GPU profile.
    selected = matching[0]
    size = selected.get("size")
    size_vram = selected.get("size_vram")
    if not isinstance(size, int) or not isinstance(size_vram, int) or size_vram < size:
        raise RuntimeError(f"model is not fully GPU-resident: {selected}")
    return {"warmup": warmup.raw, "ollama_ps": models, "model_show": client.show()}


def phase_status(path: Path, *, state: str, **extra: Any) -> None:
    current = json.loads(path.read_text()) if path.exists() else {"run_id": RUN_ID, "phases": {}}
    current.update({"state": state, "updated_at": stamp(), **extra})
    write_json(path, current)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", default=RUN_ID)
    args = parser.parse_args()
    if args.run_id != RUN_ID:
        parser.error(f"only the fixed run ID {RUN_ID} is supported")
    manifest = json.loads((ROOT / "data/manifests/queries.json").read_text())
    if len(manifest["queries"]) != 300:
        parser.error("expected immutable 300-query profiling manifest")
    run_dir = ROOT / "results/gpu_refresh" / RUN_ID
    run_dir.mkdir(parents=True, exist_ok=True)
    status_path = run_dir / "status.json"
    metadata_path = run_dir / "metadata.json"
    metadata = {"run_id": RUN_ID, "created_at": stamp(), "purpose": "repeat original 300-query x 3-repetition profiles after GPU replacement",
                "manifest": str((ROOT / "data/manifests/queries.json").resolve()),
                "manifest_checksum": manifest["checksum"], "hardware": hardware_snapshot(),
                "phase_order": [phase[0] for phase in PHASES],
                "expected_requests_per_phase": 900,
                "energy_scope": "CPU system package RAPL and whole NVIDIA GPU; RAM unavailable; not process energy"}
    if metadata_path.exists():
        existing = json.loads(metadata_path.read_text())
        if existing["manifest_checksum"] != metadata["manifest_checksum"]:
            parser.error("existing metadata belongs to another manifest")
    else:
        write_json(metadata_path, metadata)
    phase_status(status_path, state="running")
    try:
        for phase_key, model, config_path, result_id in PHASES:
            result_path = ROOT / "results/raw" / f"{result_id}.jsonl"
            rows = read_jsonl(result_path)
            if len(rows) > 900:
                raise RuntimeError(f"too many records in {result_path}: {len(rows)}")
            if rows and any(row.get("model") != model for row in rows):
                raise RuntimeError(f"model mismatch in existing records: {result_path}")
            phase_status(status_path, state="running", active_phase=phase_key,
                         completed_records=len(rows), result_id=result_id)
            if len(rows) < 900:
                cfg = yaml.safe_load(config_path.read_text())
                unload_all_router_models(cfg["ollama_url"])
                preflight = warm_and_verify(config_path, model)
                write_json(run_dir / f"{phase_key}_preflight.json", preflight)
                command = [sys.executable, str(ROOT / "scripts/run_experiment.py"),
                           "--config", str(config_path), "--manifest", str(ROOT / "data/manifests/queries.json"),
                           "--run-id", result_id]
                subprocess.run(command, cwd=ROOT, check=True)
            rows = read_jsonl(result_path)
            if len(rows) != 900 or any(row.get("error") for row in rows):
                raise RuntimeError(f"incomplete or failed phase {phase_key}: {len(rows)} records")
            evaluated = ROOT / "results/evaluations" / result_id / "evaluated_fixed.jsonl"
            subprocess.run([sys.executable, str(ROOT / "scripts/evaluate_results.py"), str(result_path),
                            "--output", str(evaluated)], cwd=ROOT, check=True)
            subprocess.run([sys.executable, str(ROOT / "scripts/generate_report.py"), str(result_path)],
                           cwd=ROOT, check=True)
            phase_status(status_path, state="running", active_phase=phase_key,
                         completed_phase=phase_key, completed_records=900, result_id=result_id)
        phase_status(status_path, state="complete", active_phase=None)
        (run_dir / "completed.marker").write_text("complete\n")
    except Exception as exc:
        phase_status(status_path, state="failed", error=repr(exc))
        raise


if __name__ == "__main__":
    main()
