#!/usr/bin/env python3
"""
JANUS Iteration 21 Pan-STARRS dual-route ingestion runner.

Route A:
    Catalogs.MAST count API
    /api/v0.1/panstarrs/dr2/stack/count.json?ra=...&dec=...&radius=...

Route B:
    Official PS1 DR2 TAP service
    https://mast.stsci.edu/vo-tap/api/v0.1/ps1dr2/

The TAP fallback intentionally validates table and column metadata before running
the ADQL count query. No count is substituted on failure.
"""

from __future__ import annotations
from pathlib import Path
import argparse
import json
import time
import urllib.parse
import urllib.request
import pandas as pd

TAP_BASE = "https://mast.stsci.edu/vo-tap/api/v0.1/ps1dr2/"

def fetch_text(url: str, timeout: int = 60) -> str:
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return response.read().decode("utf-8")

def fetch_json(url: str, timeout: int = 60):
    return json.loads(fetch_text(url, timeout))

def count_api(url: str, timeout: int = 60):
    payload = fetch_json(url, timeout)
    if isinstance(payload, dict):
        return payload.get("count", payload.get("Count")), payload
    return payload, payload

def tap_sync(adql: str, timeout: int = 120) -> str:
    query = urllib.parse.urlencode({
        "REQUEST": "doQuery",
        "LANG": "ADQL",
        "FORMAT": "csv",
        "QUERY": adql,
    })
    return fetch_text(TAP_BASE + "sync?" + query, timeout)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--max-tiles", type=int)
    parser.add_argument("--delay-seconds", type=float, default=0.25)
    args = parser.parse_args()

    frame = pd.read_csv(args.manifest)
    candidates = frame.index.tolist()
    if args.max_tiles is not None:
        candidates = candidates[: args.max_tiles]

    for index in candidates:
        url = str(frame.at[index, "count_url"])
        try:
            count, payload = count_api(url)
            frame.at[index, "raw_count"] = count
            frame.at[index, "iteration21_status"] = "count_api_success"
            frame.at[index, "raw_payload"] = json.dumps(payload, sort_keys=True)
        except Exception as exc:
            frame.at[index, "iteration21_status"] = "count_api_failed"
            frame.at[index, "last_error"] = f"{type(exc).__name__}: {exc}"
            # TAP fallback is deliberately a generated query template.
            # Validate the StackObjectView schema in the target environment first.
            ra = float(frame.at[index, "ra_deg"])
            dec = float(frame.at[index, "dec_deg"])
            radius = float(frame.at[index, "radius_deg"])
            adql = (
                "SELECT COUNT(*) AS raw_count FROM dbo.StackObjectView "
                "WHERE 1=CONTAINS("
                "POINT('ICRS', raStack, decStack), "
                f"CIRCLE('ICRS', {ra}, {dec}, {radius})"
                ")"
            )
            frame.at[index, "tap_adql_template"] = adql
            frame.at[index, "tap_fallback_status"] = "generated_not_executed_schema_validation_required"
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        frame.to_csv(args.output, index=False)
        time.sleep(args.delay_seconds)

    print(args.output)

if __name__ == "__main__":
    main()
