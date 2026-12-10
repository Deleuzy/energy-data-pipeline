"""Command line: `edp run`, `edp scope2`, `edp serve`."""

from __future__ import annotations

import argparse
import json

from edp import pipeline, scope2, store


def main(argv: list[str] | None = None) -> None:
    defaults = pipeline.Settings()
    p = argparse.ArgumentParser(prog="edp", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    run = sub.add_parser("run", help="fetch -> validate -> store -> report")
    run.add_argument("--start", default=defaults.start, help="UTC, inclusive (YYYY-MM-DDTHH:MM)")
    run.add_argument("--end", default=defaults.end, help="UTC, exclusive")
    run.add_argument("--db", default=defaults.db_path)
    run.add_argument("--cache-dir", default=defaults.cache_dir)
    run.add_argument("--report-dir", default=defaults.report_dir)
    run.add_argument("--site-csv", default=defaults.site_csv)
    run.add_argument("--site-area", default=defaults.site_area, choices=["DK1", "DK2"])
    run.add_argument("--offline", action="store_true", help="use cached responses only")
    run.add_argument("--refresh", action="store_true", help="ignore the cache and refetch")

    s2 = sub.add_parser("scope2", help="location-based scope 2 for a site CSV")
    s2.add_argument("csv")
    s2.add_argument("--area", default="DK1", choices=["DK1", "DK2"])
    s2.add_argument("--db", default=defaults.db_path)

    serve = sub.add_parser("serve", help="start the FastAPI app")
    serve.add_argument("--port", type=int, default=8000)

    ev = sub.add_parser("rag-eval", help="retrieval eval of the RAG endpoint; exits 1 below the thresholds")
    ev.add_argument("--mode", default="hybrid", choices=["bm25", "dense", "hybrid", "all"])
    ev.add_argument("--k", type=int, default=4)
    ev.add_argument("--min-hit-rate", type=float, default=0.0)
    ev.add_argument("--min-mrr", type=float, default=0.0)
    ev.add_argument("--out", help="write the full result as JSON")

    a = p.parse_args(argv)
    if a.cmd == "run":
        s = pipeline.Settings(a.start, a.end, a.db, a.cache_dir, a.report_dir, a.site_csv, a.site_area, a.offline, a.refresh)
        summary = pipeline.run(s)
        print(json.dumps({k: summary[k] for k in ("run_id", "window_utc", "row_counts", "total_flags",
                                                  "intensity_by_area", "scope2_synthetic_site")}, indent=2))
        print(f"\nReports written to {a.report_dir}/ (dashboard.html, quality_report.md, summary.json)")
    elif a.cmd == "scope2":
        engine = store.get_engine(a.db)
        result = scope2.calculate(scope2.read_site_csv(a.csv), store.hourly_intensity(engine, a.area), a.area)
        print(json.dumps(result.to_dict(), indent=2))
    elif a.cmd == "serve":
        import uvicorn

        uvicorn.run("edp.api:app", port=a.port)
    elif a.cmd == "rag-eval":
        raise SystemExit(_rag_eval(a))


def _rag_eval(a) -> int:
    from edp.rag.evaluate import evaluate, load_questions
    from edp.rag.retrieve import Retriever, e5_embedder, load_chunks

    chunks, questions = load_chunks(), load_questions()
    retriever = Retriever(chunks) if a.mode == "bm25" else Retriever(chunks, *e5_embedder())
    modes = ["bm25", "dense", "hybrid"] if a.mode == "all" else [a.mode]
    results = [evaluate(retriever, questions, k=a.k, mode=m) for m in modes]
    print(f"{len(questions)} questions, {len(chunks)} chunks, top {a.k}")
    print(f"{'mode':8} {'hit rate':>8} {'MRR':>6} {'Danish':>7} {'English':>8}")
    for r in results:
        print(f"{r['mode']:8} {r['hit_rate']:8.2f} {r['mrr']:6.2f} {r['hit_rate_da']:7.2f} {r['hit_rate_en']:8.2f}")
    for row in results[-1]["rows"]:
        if not row["hit"]:
            print(f"MISS ({results[-1]['mode']}): {row['question']} -> {row['top']}")
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
    last = results[-1]
    if last["hit_rate"] < a.min_hit_rate or last["mrr"] < a.min_mrr:
        print(f"FAIL: {last['mode']} hit rate {last['hit_rate']:.2f} (min {a.min_hit_rate}), "
              f"MRR {last['mrr']:.2f} (min {a.min_mrr})")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    main()
