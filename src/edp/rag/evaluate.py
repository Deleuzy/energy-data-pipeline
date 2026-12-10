"""Retrieval eval: for each question, is a chunk from an expected dataset in the top k?

Runs in CI without any API key. Generation quality needs an LLM and is checked
separately (rag/eval_generation.py).
"""

from __future__ import annotations

import json
from pathlib import Path

from edp.rag.retrieve import ROOT, Retriever

EVAL_FILE = ROOT / "rag" / "eval_questions.jsonl"


def load_questions(path: Path | str = EVAL_FILE) -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def evaluate(retriever: Retriever, questions: list[dict], k: int = 4, mode: str = "hybrid") -> dict:
    rows = []
    for q in questions:
        hits = retriever.search(q["question"], k=k, mode=mode)
        datasets = [c.dataset for c, _ in hits]
        rank = next((i + 1 for i, d in enumerate(datasets) if d in q["expected_datasets"]), None)
        rows.append({"question": q["question"], "lang": q["lang"], "expected": q["expected_datasets"],
                     "top": datasets, "hit": rank is not None, "rank": rank})
    n = len(rows)
    return {
        "mode": mode, "k": k, "questions": n,
        "hit_rate": sum(r["hit"] for r in rows) / n,
        "mrr": sum(1 / r["rank"] for r in rows if r["rank"]) / n,
        "hit_rate_da": _rate([r for r in rows if r["lang"] == "da"]),
        "hit_rate_en": _rate([r for r in rows if r["lang"] == "en"]),
        "rows": rows,
    }


def _rate(rows: list[dict]) -> float | None:
    return sum(r["hit"] for r in rows) / len(rows) if rows else None
