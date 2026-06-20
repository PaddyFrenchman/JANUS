#!/usr/bin/env python3
"""
JANUS Iteration 20 Pan-STARRS DR2 checkpoint downloader.

Reads the retry manifest and resumes pending or failed tile-count queries.
Writes a checkpoint after each tile. No count is invented on failure.

Official endpoint pattern:
    /api/v0.1/panstarrs/dr2/stack/count.json?ra=...&dec=...&radius=...
"""

from __future__ import annotations
from pathlib import Path
import argparse
import json
import time
import urllib.request
import pandas as pd

def fetch_json(url: str, timeout: int):
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))

def normalize_count(payload):
    if isinstance(payload, dict):
        return payload.get("count", payload.get("Count"))
    return payload

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--delay-seconds", type=float, default=0.25)
    parser.add_argument("--timeout-seconds", type=int, default=60)
    parser.add_argument("--max-tiles", type=int)
    args = parser.parse_args()

    output = Path(args.output)
    if output.exists():
        frame = pd.read_csv(output)
    else:
        frame = pd.read_csv(args.manifest)

    candidates = frame.index[
        frame["ingestion_status"].isin(
            ["pending_network_enabled_execution", "failed", "retry"]
        )
    ].tolist()
    if args.max_tiles is not None:
        candidates = candidates[: args.max_tiles]

    for index in candidates:
        url = str(frame.at[index, "count_url"])
        frame.at[index, "attempt_count"] = int(frame.at[index, "attempt_count"]) + 1
        try:
            payload = fetch_json(url, args.timeout_seconds)
            frame.at[index, "raw_count"] = normalize_count(payload)
            frame.at[index, "ingestion_status"] = "success"
            frame.at[index, "last_error"] = ""
            frame.at[index, "raw_payload"] = json.dumps(payload, sort_keys=True)
        except Exception as exc:
            frame.at[index, "ingestion_status"] = "failed"
            frame.at[index, "last_error"] = f"{type(exc).__name__}: {exc}"
        output.parent.mkdir(parents=True, exist_ok=True)
        frame.to_csv(output, index=False)
        time.sleep(args.delay_seconds)

    print(output)

if __name__ == "__main__":
    main()
