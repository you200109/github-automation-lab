#!/usr/bin/env python3
"""Download OKX ETH-USDT-SWAP funding-rate history for one [start, end] window."""

from __future__ import annotations

import csv
import json
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://www.okx.com/api/v5/public/funding-rate-history"
INST_ID = "ETH-USDT-SWAP"


def fetch_page(cursor: int) -> list[dict]:
    params = urllib.parse.urlencode({"instId": INST_ID, "limit": "100", "after": str(cursor)})
    req = urllib.request.Request(
        f"{BASE}?{params}", headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if payload.get("code") != "0":
        raise RuntimeError(f"OKX error: {payload.get('code')} {payload.get('msg')}")
    return payload.get("data", [])


def main() -> None:
    start = int(os.environ["START_MS"])
    end = int(os.environ["END_MS"])
    label = os.environ["LABEL"]

    rows: dict[str, dict] = {}
    cursor = end
    pages = 0
    while cursor > start and pages < 120:
        batch = fetch_page(cursor)
        if not batch:
            break
        oldest = cursor
        for item in batch:
            ts = int(item["fundingTime"])
            oldest = min(oldest, ts)
            if start <= ts <= end:
                rows[item["fundingTime"]] = item
        if oldest >= cursor:
            break
        cursor = oldest
        pages += 1
        time.sleep(0.12)

    ordered = [rows[k] for k in sorted(rows, key=int)]
    out = Path(f"data/okx_funding_{label}.csv")
    out.parent.mkdir(exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["fundingTime", "fundingRate", "realizedRate", "method"])
        for item in ordered:
            writer.writerow(
                [
                    item.get("fundingTime", ""),
                    item.get("fundingRate", ""),
                    item.get("realizedRate", ""),
                    item.get("method", ""),
                ]
            )
    print(f"label={label} pages={pages} rows={len(ordered)}")


if __name__ == "__main__":
    main()
