"""Turn retrieved chunks into an answer with numbered citations."""

from __future__ import annotations

import os

import requests

from edp.rag.retrieve import Chunk

GROQ_BASE = "https://api.groq.com/openai/v1"
GROQ_MODEL = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")
# Tried in order if the configured model is retired (Groq retires models often).
FALLBACK_MODELS = ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "openai/gpt-oss-120b", "openai/gpt-oss-20b"]

SYSTEM = (
    "You answer questions about Danish electricity data from Energinet's Energi Data Service. "
    "Use only the numbered sources. Cite them like [1] after each claim. "
    "If the sources do not contain the answer, say so. "
    "Answer in the language of the question (Danish or English), in at most four sentences."
)

_model_in_use: str | None = None


def citations(hits: list[tuple[Chunk, float]]) -> list[dict]:
    return [{"n": i + 1, "dataset": c.dataset, "title": c.title, "section": c.section,
             "url": c.url, "text": c.text[:600]} for i, (c, _) in enumerate(hits)]


def _chat(key: str, model: str, messages: list[dict]) -> requests.Response:
    return requests.post(f"{GROQ_BASE}/chat/completions", headers={"Authorization": f"Bearer {key}"},
                         json={"model": model, "temperature": 0, "messages": messages}, timeout=30)


def _available_model(key: str) -> str | None:
    r = requests.get(f"{GROQ_BASE}/models", headers={"Authorization": f"Bearer {key}"}, timeout=15)
    r.raise_for_status()
    ids = [m["id"] for m in r.json().get("data", [])]
    return next((m for m in FALLBACK_MODELS if m in ids), None)


def _error_text(e: Exception) -> str:
    resp = getattr(e, "response", None)
    if resp is None:
        return type(e).__name__
    try:
        detail = resp.json().get("error", {}).get("message", "")
    except ValueError:
        detail = ""
    return f"HTTP {resp.status_code} {detail}".strip()


def answer(question: str, hits: list[tuple[Chunk, float]]) -> dict:
    global _model_in_use
    cites = citations(hits)
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        return {"mode": "retrieval_only",
                "answer": "No language model is configured, so here are the most relevant passages.",
                "citations": cites}
    context = "\n\n".join(f"[{c['n']}] {c['title']}, {c['section']}: {c['text']}" for c in cites)
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": f"Sources:\n{context}\n\nQuestion: {question}"}]
    model = _model_in_use or GROQ_MODEL
    try:
        r = _chat(key, model, messages)
        if r.status_code in (400, 404) and "model" in r.text.lower():
            # The model was retired or renamed: pick one Groq still serves.
            replacement = _available_model(key)
            if replacement and replacement != model:
                model = replacement
                r = _chat(key, model, messages)
        r.raise_for_status()
        text = r.json()["choices"][0]["message"]["content"]
        _model_in_use = model
    except (requests.RequestException, KeyError, ValueError) as e:
        # The model is optional: if it fails, still return the sources.
        return {"mode": "retrieval_only",
                "answer": f"The language model did not answer ({_error_text(e)}), so here are the most relevant passages.",
                "citations": cites}
    return {"mode": "llm", "model": model, "answer": text, "citations": cites}
