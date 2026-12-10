"""Deploy one git commit to a Hugging Face Space (Gradio SDK).

Docker Spaces need a paid PRO plan, Gradio Spaces on the free tier do not. So
the Space gets the source of the exact commit that was tested (not the Docker
image): src/, the RAG corpus, the sample data and deploy/hf_space/app.py,
which serves the same FastAPI app. Usage (HF_TOKEN in the environment):

    python scripts/deploy_hf_space.py --space <user>/edp-staging --version <git sha> [--source .]

The Space must exist (create it once in the HF UI: Gradio, Blank, Free tier).
Prints the Space's public URL.
"""

from __future__ import annotations

import argparse
import os
import shutil
import tempfile
from pathlib import Path

from huggingface_hub import HfApi

README = """---
title: Energy data pipeline ({env})
sdk: gradio
app_file: app.py
pinned: false
license: mit
short_description: Energinet CO2 data API and RAG, deployed by GitHub Actions
---

Deployed automatically from https://github.com/Deleuzy/energy-data-pipeline
at commit `{version}`. Do not edit here: every release overwrites this Space.
"""


def stage(source: Path, version: str, env: str, out: Path) -> None:
    shutil.copytree(source / "src", out / "src", ignore=shutil.ignore_patterns("__pycache__", "*.egg-info"))
    shutil.copytree(source / "rag" / "corpus", out / "rag" / "corpus")
    shutil.copytree(source / "tests" / "fixtures" / "raw", out / "sample" / "raw")
    shutil.copy(source / "tests" / "fixtures" / "site_small.csv", out / "sample" / "site_small.csv")
    shutil.copy(source / "examples" / "synthetic_site_hourly.csv", out / "sample" / "synthetic_site_hourly.csv")
    shutil.copy(source / "deploy" / "hf_space" / "app.py", out / "app.py")
    shutil.copy(source / "deploy" / "hf_space" / "requirements.txt", out / "requirements.txt")
    (out / "VERSION").write_text(version + "\n")
    (out / "README.md").write_text(README.format(env=env, version=version))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--space", required=True, help="owner/name")
    p.add_argument("--version", required=True, help="git SHA being deployed")
    p.add_argument("--source", default=".", help="checkout of that commit")
    a = p.parse_args()

    api = HfApi(token=os.environ["HF_TOKEN"])
    if os.environ.get("GROQ_API_KEY"):
        api.add_space_secret(a.space, "GROQ_API_KEY", os.environ["GROQ_API_KEY"])
    env = a.space.split("/")[1].removeprefix("edp-")
    with tempfile.TemporaryDirectory() as tmp:
        stage(Path(a.source), a.version, env, Path(tmp))
        api.upload_folder(repo_id=a.space, repo_type="space", folder_path=tmp,
                          commit_message=f"Deploy {a.version}", delete_patterns=["*"])
    owner, name = a.space.split("/")
    print(f"https://{owner.lower()}-{name.lower()}.hf.space".replace("_", "-"))


if __name__ == "__main__":
    main()
