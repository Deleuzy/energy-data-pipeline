"""Deploy one image tag to a Hugging Face Space (Docker SDK).

The Space holds only a README (Space settings) and a one-line Dockerfile that
points at the image already built and tested in GHCR, so the Space runs exactly
that image. Usage (in GitHub Actions, HF_TOKEN in the environment):

    python scripts/deploy_hf_space.py --space <user>/edp-staging --image ghcr.io/...:sha-<commit>

Prints the Space's public URL. Not used now: since 2026 Hugging Face requires a
PRO subscription to host Docker Spaces, even on free CPU hardware.
"""

from __future__ import annotations

import argparse
import os

from huggingface_hub import CommitOperationAdd, HfApi

README = """---
title: Energy data pipeline ({env})
sdk: docker
app_port: 8000
pinned: false
license: mit
---

Deployed automatically from https://github.com/Deleuzy/energy-data-pipeline.
Image: `{image}`. Do not edit here: every release overwrites this Space.
"""


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--space", required=True, help="owner/name")
    p.add_argument("--image", required=True)
    a = p.parse_args()

    api = HfApi(token=os.environ["HF_TOKEN"])
    # Create the Space only if it is missing (it can also be made by hand once,
    # in the Hugging Face UI: SDK Docker, hardware CPU basic, which is free).
    if not api.repo_exists(a.space, repo_type="space"):
        api.create_repo(a.space, repo_type="space", space_sdk="docker")
    if os.environ.get("GROQ_API_KEY"):
        api.add_space_secret(a.space, "GROQ_API_KEY", os.environ["GROQ_API_KEY"])
    env = a.space.split("/")[1].removeprefix("edp-")
    api.create_commit(
        a.space, repo_type="space", commit_message=f"Deploy {a.image}",
        operations=[
            CommitOperationAdd("README.md", README.format(env=env, image=a.image).encode()),
            CommitOperationAdd("Dockerfile", f"FROM {a.image}\n".encode()),
        ],
    )
    owner, name = a.space.split("/")
    print(f"https://{owner.lower()}-{name.lower()}.hf.space".replace("_", "-"))


if __name__ == "__main__":
    main()
