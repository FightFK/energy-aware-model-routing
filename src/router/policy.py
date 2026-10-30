"""Small, deterministic router using only features available before inference."""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Any

from src.utils.features import prompt_features

TASKS = {"squad_v2": "extractive_qa", "gsm8k": "math_reasoning", "mbpp": "code_generation"}


def infer_task(prompt: str) -> str:
    lower = prompt.lower()
    if "context:" in lower and "question:" in lower:
        return "extractive_qa"
    if "task:\n" in lower or any(x in lower for x in ("write executable python", "write code", "write a function", "python", "function")):
        return "code_generation"
    if "final answer:" in lower or any(x in lower for x in ("calculate", "how many", "how much", "solve this mathematical")):
        return "math_reasoning"
    return "other"


@dataclass(frozen=True)
class Decision:
    task_family: str
    model_key: str
    model: str
    reason: str
    features: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def decide(prompt: str, config: dict[str, Any], task_family: str | None = None) -> Decision:
    family = TASKS.get(task_family or "", task_family) if task_family else infer_task(prompt)
    if family not in {*TASKS.values(), "other"}:
        raise ValueError(f"unsupported task family: {family}")
    dataset = {v: k for k, v in TASKS.items()}.get(family, "other")
    features = prompt_features(prompt, dataset)
    features["task_family"] = family
    rules = config["rules"]
    if family == "extractive_qa":
        key = "large" if features["prompt_word_count"] >= rules["qa_large_prompt_words_at_least"] else "small"
        reason = "long QA prompt" if key == "large" else "short QA prompt"
    elif family == "math_reasoning":
        # The fixed GSM8K prompt has an instruction paragraph followed by the
        # original word problem. Other prompts are counted in full.
        question = prompt.split("\n\n", 1)[-1] if "solve this mathematical word problem" in prompt.lower() else prompt
        question_words = len(re.findall(r"\b\w+\b", question))
        question_numbers = len(re.findall(r"(?<!\w)[+-]?\d[\d,]*(?:\.\d+)?(?!\w)", question))
        features["question_word_count"] = question_words
        features["question_numeric_literal_count"] = question_numbers
        key = "medium" if (question_words <= rules["math_medium_question_words_at_most"]
                           and question_numbers <= rules["math_medium_numeric_literals_at_most"]) else "large"
        reason = "short math question with few numbers" if key == "medium" else "math question with more text or numbers"
    elif family == "code_generation":
        key = rules["code_model"]
        reason = "code profile: 4B has no aggregate Pass@1 gain over 2B"
    else:
        key = rules["fallback_model"]
        reason = "task type uncertain"
    if key not in config["models"]:
        raise ValueError(f"unknown model key in router rule: {key}")
    return Decision(family, key, config["models"][key], reason, features)
