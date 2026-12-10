"""Turn retrieved chunks into an answer with numbered citations."""

from __future__ import annotations

import os

import requests

from edp.rag.retrieve import Chunk

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = os.environ.get("GROQ_MODEL", "llama-3.1-8b-instant")

SYSTEM = (
    "You answer questions about Danish electricity data from Energinet's Energi Data Service. "
    "Use only the numbered sources. Cite them like [1] after each claim. "
    "If the sources do not contain the answer, say so. "
    "Answer in the language of the question (Danish or English), in at most four sentences."
)


def citations(hits: list[tuple[Chunk, float]]) -> list[dict]:
    return [{"n": i + 1, "dataset": c.dataset, "title": c.title, "section": c.section,
             "url": c.url, "text": c.text[:600]} for i, (c, _) in enumerate(hits)]


def answer(question: str, hits: list[tuple[Chunk, float]]) -> dict:
    cites = citations(hits)
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        return {"mode": "retrieval_only",
                "answer": "No language model is configured, so here are the most relevant passages.",
                "citations": cites}
    context = "\n\n".join(f"[{c['n']}] {c['title']}, {c['section']}: {c['text']}" for c in cites)
    try:
        r = requests.post(
            GROQ_URL,
            headers={"Authorization": f"Bearer {key}"},
            json={"model": GROQ_MODEL, "temperature": 0,
                  "messages": [{"role": "system", "content": SYSTEM},
                               {"role": "user", "content": f"Sources:\n{context}\n\nQuestion: {question}"}]},
            timeout=30,
        )
        r.raise_for_status()
        text = r.json()["choices"][0]["message"]["content"]
    except (requests.RequestException, KeyError, ValueError) as e:
        # The model is optional: if it fails, still return the sources.
        return {"mode": "retrieval_only",
                "answer": f"The language model did not answer ({type(e).__name__}), so here are the most relevant passages.",
                "citations": cites}
    return {"mode": "llm", "model": GROQ_MODEL,
            "answer": text, "citations": cites}
