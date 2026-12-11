"""RAG tests without the embedding model: chunking, BM25, fusion, the /ask endpoint."""

import pytest
from fastapi.testclient import TestClient

from edp import api
from edp.rag import answer
from edp.rag.evaluate import evaluate, load_questions
from edp.rag.retrieve import Retriever, load_chunks, reciprocal_rank_fusion, tokenize


@pytest.fixture(scope="module")
def retriever():
    return Retriever(load_chunks())


def test_chunks_cover_every_dataset_with_sources():
    chunks = load_chunks()
    assert len({c.dataset for c in chunks}) == 12
    assert all(c.url.startswith("https://www.energidataservice.dk/") for c in chunks)


def test_tokenize_splits_column_names():
    assert tokenize("CO2PerkWh") == ["co2", "perk", "wh"]


def test_rrf_rewards_agreement():
    fused = reciprocal_rank_fusion([[1, 2, 3], [2, 1, 4]])
    assert {fused[0][0], fused[1][0]} == {1, 2}
    assert fused[-1][0] in (3, 4)


def test_bm25_finds_settlement_delay(retriever):
    top = retriever.search("settlement data 99.9 percent correct", k=1, mode="bm25")
    assert top[0][0].dataset == "ProductionConsumptionSettlement"


def test_eval_set_is_well_formed():
    qs = load_questions()
    assert 10 <= len(qs) <= 20
    assert {q["lang"] for q in qs} == {"da", "en"}
    datasets = {c.dataset for c in load_chunks()}
    assert all(set(q["expected_datasets"]) <= datasets for q in qs)


def test_bm25_eval_runs(retriever):
    result = evaluate(retriever, load_questions(), k=4, mode="bm25")
    assert result["hit_rate"] >= 0.7  # BM25 alone; the hybrid gate runs in the rag-eval CI job


def test_ask_without_llm_returns_sources(retriever, monkeypatch):
    monkeypatch.setattr(api, "_retriever", retriever)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    r = TestClient(api.app).post("/ask", json={"question": "When is the CO2 prognosis released?"})
    assert r.status_code == 200
    body = r.json()
    assert body["mode"] == "retrieval_only"
    assert body["citations"][0]["url"].startswith("https://www.energidataservice.dk/")


def test_ask_with_llm_passes_numbered_sources(retriever, monkeypatch):
    sent = {}

    class Resp:
        status_code = 200
        text = ""
        def raise_for_status(self): ...
        def json(self): return {"choices": [{"message": {"content": "At 15:00 [1]."}}]}

    def fake_post(url, headers, json, timeout):
        sent.update(json)
        return Resp()

    monkeypatch.setattr(api, "_retriever", retriever)
    monkeypatch.setenv("GROQ_API_KEY", "test")
    monkeypatch.setattr(answer.requests, "post", fake_post)
    body = TestClient(api.app).post("/ask", json={"question": "When is the CO2 prognosis released?"}).json()
    assert body["mode"] == "llm" and body["answer"] == "At 15:00 [1]."
    assert "[1]" in sent["messages"][1]["content"]


def test_ask_rejects_empty_question():
    assert TestClient(api.app).post("/ask", json={"question": ""}).status_code == 422


def test_ask_falls_back_when_llm_fails(retriever, monkeypatch):
    def broken_post(*a, **kw):
        raise answer.requests.ConnectionError("down")

    monkeypatch.setattr(api, "_retriever", retriever)
    monkeypatch.setenv("GROQ_API_KEY", "test")
    monkeypatch.setattr(answer.requests, "post", broken_post)
    body = TestClient(api.app).post("/ask", json={"question": "When is the CO2 prognosis released?"}).json()
    assert body["mode"] == "retrieval_only" and body["citations"]


def test_ask_switches_model_when_retired(retriever, monkeypatch):
    calls = []

    class Resp:
        def __init__(self, status, body):
            self.status_code, self._body, self.text = status, body, str(body)
        def raise_for_status(self):
            if self.status_code >= 400:
                raise answer.requests.HTTPError(response=self)
        def json(self): return self._body

    def fake_post(url, headers, json, timeout):
        calls.append(json["model"])
        if json["model"] == "old-model":
            return Resp(400, {"error": {"message": "The model old-model has been decommissioned"}})
        return Resp(200, {"choices": [{"message": {"content": "Kl. 15 [1]."}}]})

    def fake_get(url, headers, timeout):
        return Resp(200, {"data": [{"id": "llama-3.1-8b-instant"}]})

    monkeypatch.setattr(api, "_retriever", retriever)
    monkeypatch.setenv("GROQ_API_KEY", "test")
    monkeypatch.setattr(answer, "GROQ_MODEL", "old-model")
    monkeypatch.setattr(answer, "_model_in_use", None)
    monkeypatch.setattr(answer.requests, "post", fake_post)
    monkeypatch.setattr(answer.requests, "get", fake_get)
    body = TestClient(api.app).post("/ask", json={"question": "Hvornår kommer prognosen?"}).json()
    assert body["mode"] == "llm" and body["model"] == "llama-3.1-8b-instant"
    assert calls == ["old-model", "llama-3.1-8b-instant"]
