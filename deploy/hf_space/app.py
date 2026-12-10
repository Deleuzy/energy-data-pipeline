"""Hugging Face Space entry point (Gradio SDK).

Docker Spaces need a paid plan, so the Space runs the same git commit as the
Docker image instead: it seeds the sample database, starts a small Gradio page
for the RAG endpoint on port 7860 and serves the same FastAPI routes next to it.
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
    sources = "\n\n".join(
        f"[{c['n']}] {c['title']}, {c['section']}\n{c['url']}\n{c['text'][:400]}" for c in result["citations"]
    )
    return f"{result['answer']}\n\n{sources}"


with gr.Blocks(title="Energinet data docs") as demo:
    gr.Markdown(f"### Ask about Energinet's open datasets (version `{os.environ['APP_VERSION'][:7]}`)\n"
                "API: /health, /intensity, /quality, /dashboard, POST /ask. "
                "Source: github.com/Deleuzy/energy-data-pipeline")
    q = gr.Textbox(label="Question (Danish or English)")
    out = gr.Textbox(label="Answer and sources", lines=18)
    q.submit(ask, q, out)
    gr.Button("Ask").click(ask, q, out)


API_PATHS = {"/health", "/intensity", "/quality", "/scope2", "/dashboard", "/ask"}

if __name__ == "__main__":
    api.get_retriever()  # load the model before taking traffic
    # Start through Gradio's own launcher: on ZeroGPU hardware this is where
    # Hugging Face checks for the GPU function. Then put the API routes in front
    # of Gradio's, so /health, /ask and the rest answer as in the Docker image.
    demo.queue().launch(server_name="0.0.0.0", server_port=7860, prevent_thread_lock=True,
                        ssr_mode=False)  # SSR puts a Node server in front of every path
    for route in api.app.router.routes:
        if getattr(route, "path", None) in API_PATHS:
            demo.app.router.routes.insert(0, route)
    demo.block_thread()
