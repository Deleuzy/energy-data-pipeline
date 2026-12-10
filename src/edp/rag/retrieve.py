"""Chunking, BM25, dense retrieval and hybrid fusion."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Sequence

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
CORPUS_DIR = ROOT / "rag" / "corpus"
EMBED_MODEL = "intfloat/multilingual-e5-small"
COLUMNS_PER_CHUNK = 6

EmbedFn = Callable[[Sequence[str]], np.ndarray]


@dataclass
class Chunk:
    id: str
    dataset: str
    title: str
    url: str
    section: str
    text: str

    @property
    def full_text(self) -> str:
        return f"{self.title}. {self.section}. {self.text}"


def load_chunks(corpus_dir: Path | str = CORPUS_DIR) -> list[Chunk]:
    """One chunk per section; the column list is cut into groups of a few columns."""
    chunks: list[Chunk] = []
    for path in sorted(Path(corpus_dir).glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        url = re.search(r"^Source: (\S+)", text, re.M).group(1)
        head, *sections = re.split(r"^## ", text, flags=re.M)
        parts = [("Overview", head.split("\n", 1)[1])]
        for sec in sections:
            name, body = sec.split("\n", 1)
            if name.strip() == "Columns":
                cols = [c for c in re.split(r"\n(?=- \*\*)", body.strip()) if c.strip()]
                for i in range(0, len(cols), COLUMNS_PER_CHUNK):
                    parts.append((f"Columns {i // COLUMNS_PER_CHUNK + 1}", "\n".join(cols[i:i + COLUMNS_PER_CHUNK])))
            else:
                parts.append((name.strip(), body))
        for i, (section, body) in enumerate(parts):
            body = re.sub(r"\s+", " ", body).strip()
            if body:
                chunks.append(Chunk(f"{path.stem}#{i}", path.stem, title, url, section, body))
    return chunks


def tokenize(text: str) -> list[str]:
    # Split CamelCase column names too, so "CO2PerkWh" also matches "kWh".
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    return re.findall(r"\w+", text.lower())


def e5_embedder(model_name: str = EMBED_MODEL) -> tuple[EmbedFn, EmbedFn]:
    """Return (embed_queries, embed_passages) for an E5 model, on CPU."""
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(model_name, device="cpu")

    def enc(prefix: str) -> EmbedFn:
        return lambda texts: model.encode([prefix + t for t in texts], normalize_embeddings=True,
                                          convert_to_numpy=True).astype("float32")

    return enc("query: "), enc("passage: ")


class Retriever:
    """mode: "bm25", "dense" or "hybrid" (dense needs embedders)."""

    def __init__(self, chunks: list[Chunk], embed_query: EmbedFn | None = None,
                 embed_passages: EmbedFn | None = None):
        from rank_bm25 import BM25Okapi

        self.chunks = chunks
        self.bm25 = BM25Okapi([tokenize(c.full_text) for c in chunks])
        self.embed_query = embed_query
        self.index = None
        if embed_query and embed_passages:
            import faiss

            vecs = embed_passages([c.full_text for c in chunks])
            self.index = faiss.IndexFlatIP(vecs.shape[1])  # cosine, vectors are normalised
            self.index.add(vecs)

    def _bm25_ranking(self, query: str) -> list[int]:
        scores = self.bm25.get_scores(tokenize(query))
        return [int(i) for i in np.argsort(-scores) if scores[i] > 0]

    def _dense_ranking(self, query: str, n: int) -> list[int]:
        _, idx = self.index.search(self.embed_query([query]), n)
        return [int(i) for i in idx[0] if i >= 0]

    def search(self, query: str, k: int = 4, mode: str = "hybrid") -> list[tuple[Chunk, float]]:
        if mode != "bm25" and self.index is None:
            mode = "bm25"
        n = min(len(self.chunks), 50)
        rankings = []
        if mode in ("bm25", "hybrid"):
            rankings.append(self._bm25_ranking(query)[:n])
        if mode in ("dense", "hybrid"):
            rankings.append(self._dense_ranking(query, n))
        fused = reciprocal_rank_fusion(rankings)
        return [(self.chunks[i], s) for i, s in fused[:k]]


def reciprocal_rank_fusion(rankings: list[list[int]], k: int = 60) -> list[tuple[int, float]]:
    """Merge ranked lists: each item scores sum(1 / (k + rank))."""
    scores: dict[int, float] = {}
    for ranking in rankings:
        for rank, item in enumerate(ranking):
            scores[item] = scores.get(item, 0.0) + 1.0 / (k + rank + 1)
    return sorted(scores.items(), key=lambda x: -x[1])
