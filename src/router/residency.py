"""Keep at most one router model resident during sequential live inference."""
from __future__ import annotations

import fcntl
from pathlib import Path
from typing import Any, Iterable

import requests


def acquire_router_lock(path: Path):
    """Reject overlapping router commands that could change model residency."""
    path.parent.mkdir(parents=True, exist_ok=True)
    stream = path.open("a+")
    try:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        stream.close()
        raise RuntimeError("another router request is running; single-model mode is sequential") from None
    return stream


def loaded_models(base_url: str, timeout_s: float, session: Any = requests) -> list[str]:
    response = session.get(base_url.rstrip("/") + "/api/ps", timeout=timeout_s)
    response.raise_for_status()
    return [model["name"] for model in response.json().get("models", [])]


def plan_unloads(loaded: Iterable[str], selected: str, managed: Iterable[str]) -> list[str]:
    managed_names = set(managed)
    if selected not in managed_names:
        raise ValueError(f"selected model is not managed by router: {selected}")
    loaded_names = list(loaded)
    foreign = set(loaded_names) - managed_names
    if foreign:
        raise RuntimeError(f"unrelated Ollama models are loaded; refusing to unload them: {sorted(foreign)}")
    return [name for name in loaded_names if name != selected]


def unload_models(base_url: str, names: Iterable[str], timeout_s: float,
                  session: Any = requests) -> None:
    # Ollama documents an empty generate request with keep_alive=0 as an unload.
    for name in names:
        response = session.post(base_url.rstrip("/") + "/api/generate",
                                json={"model": name, "keep_alive": 0, "stream": False},
                                timeout=timeout_s)
        response.raise_for_status()


def verify_single_resident(loaded: Iterable[str], selected: str,
                           *, require_selected: bool) -> None:
    names = list(loaded)
    if len(names) > 1 or any(name != selected for name in names) or (require_selected and not names):
        raise RuntimeError(f"single-model residency failed: selected {selected}, found {names}")
