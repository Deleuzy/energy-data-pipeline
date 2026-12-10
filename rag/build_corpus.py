"""Download the public documentation of a few Energi Data Service datasets and
save it as small markdown files in rag/corpus/ (committed, so CI and the image
work offline). Source: https://api.energidataservice.dk/meta/dataset/<name>,
published by Energinet. Run again to refresh:  python rag/build_corpus.py
"""

from __future__ import annotations

import ast
import json
import time
from pathlib import Path

import requests

DATASETS = [
    "CO2Emis", "CO2EmisProg", "DeclarationGridEmission", "DeclarationProduction",
    "ProductionConsumptionSettlement", "PowerSystemRightNow", "DayAheadPrices",
    "Elspotprices", "ElectricityBalanceNonv", "Forecasts_Hour",
    "ElectricityProdex5MinRealtime", "CapacityAuctionDK1",
]
OUT = Path(__file__).parent / "corpus"


def to_markdown(meta: dict) -> str:
    cols = meta.get("columns") or []
    if isinstance(cols, str):
        cols = ast.literal_eval(cols)
    url = f"https://www.energidataservice.dk/tso-electricity/{meta['datasetName']}"
    parts = [
        f"# {meta['title']} ({meta['datasetName']})",
        f"Source: {url}",
        f"Resolution: {meta.get('resolution', '')}. Data from: {meta.get('dataFrom', '')}. "
        f"Update frequency: {meta.get('updateFrequency', '')}.",
        "## Description", (meta.get("description") or "").strip(),
    ]
    if (meta.get("comment") or "").strip():
        parts += ["## Comment", meta["comment"].strip()]
    if (meta.get("caution") or "").strip():
        parts += ["## Caution", meta["caution"].strip()]
    parts.append("## Columns")
    for c in cols:
        unit = f" ({c['unit']})" if c.get("unit") else ""
        parts.append(f"- **{c['dbColumn']}**{unit}: {(c.get('description') or '').strip()}")
    return "\n\n".join(parts) + "\n"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name in DATASETS:
        r = requests.get(f"https://api.energidataservice.dk/meta/dataset/{name}", timeout=30)
        r.raise_for_status()
        (OUT / f"{name}.md").write_text(to_markdown(r.json()), encoding="utf-8")
        print("saved", name)
        time.sleep(1)


if __name__ == "__main__":
    main()
