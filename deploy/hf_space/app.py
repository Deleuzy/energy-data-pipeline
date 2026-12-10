"""Hugging Face Space entry point (Gradio SDK).

Docker Spaces need a paid plan, so the Space runs the same git commit as the
Docker image instead: it seeds the sample database, then serves the same
FastAPI app on port 7860 with a small Gradio page at /ui for the RAG endpoint.
"""

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "src"))
os.environ.setdefault("EDP_DB", "/tmp/edp/energy.db")
os.environ.setdefault("EDP_REPORT_DIR", "/tmp/edp/reports")
os.environ.setdefault("EDP_RAG_CORPUS", str(HERE / "rag" / "corpus"))
os.environ["APP_VERSION"] = (HERE / "VERSION").read_text().strip()

if not Path(os.environ["EDP_DB"]).exists():
    subprocess.run(
        [sys.executable, "-m", "edp.cli", "run", "--offline",
         "--start", "2026-10-13T06:00", "--end", "2026-10-13T09:00",
         "--cache-dir", str(HERE / "sample" / "raw"), "--site-csv", str(HERE / "sample" / "site_small.csv"),
         "--db", os.environ["EDP_DB"], "--report-dir", os.environ["EDP_REPORT_DIR"]],
        check=True, env={**os.environ, "PYTHONPATH": str(HERE / "src")},
    )

import gradio as gr  # noqa: E402
import spaces  # noqa: E402  (preinstalled on Hugging Face)
import uvicorn  # noqa: E402
from fastapi.responses import RedirectResponse  # noqa: E402

from edp import api  # noqa: E402
from edp.rag.answer import answer  # noqa: E402


# The free Gradio tier on Hugging Face is ZeroGPU, which only starts an app that
# declares at least one GPU function. The app runs on CPU and never calls this.
@spaces.GPU
def _declare_gpu() -> int:
    return 0


def ask(question: str) -> str:
    hits = api.get_retriever().search(question, k=4)
    result = answer(question, hits)
    sources = "\n".join(f"[{c['n']}] {c['title']}, {c['section']}: {c['url']}" for c in result["citations"])
    return f"{result['answer']}\n\nSources:\n{sources}"


with gr.Blocks(title="Energinet data docs") as demo:
    gr.Markdown(f"### Ask about Energinet's open datasets (version `{os.environ['APP_VERSION'][:7]}`)\n"
                "API docs: [/docs](/docs). Source: github.com/Deleuzy/energy-data-pipeline")
    q = gr.Textbox(label="Question (Danish or English)")
    out = gr.Textbox(label="Answer", lines=10)
    q.submit(ask, q, out)
    gr.Button("Ask").click(ask, q, out)


@api.app.get("/", include_in_schema=False)
def root():
    return RedirectResponse("/ui")


app = gr.mount_gradio_app(api.app, demo, path="/ui")

if __name__ == "__main__":
    api.get_retriever()  # load the model before taking traffic
    uvicorn.run(app, host="0.0.0.0", port=7860)
