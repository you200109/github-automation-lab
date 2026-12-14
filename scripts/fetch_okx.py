#!/usr/bin/env python3
"""Download OKX ETH-USDT-SWAP candles for one [start, end] window via public API."""

from __future__ import annotations

import csv
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://www.okx.com/api/v5/market/history-candles"
INST_ID = "ETH-USDT-SWAP"


def fetch_page(cursor: int, bar: str) -> list[list[str]]:
    params = urllib.parse.urlencode(
        {"instId": INST_ID, "bar": bar, "limit": "300", "after": str(cursor)}
    )
    req = urllib.request.Request(
        f"{BASE}?{params}", headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = resp.read().decode("utf-8")
    data = __import__("json").loads(payload)
    if data.get("code") != "0":
        raise RuntimeError(f"OKX error: {data.get('code')} {data.get('msg')}")
    return data.get("data", [])


def main() -> None:
    bar = os.environ["BAR"]
    start = int(os.environ["START_MS"])
    end = int(os.environ["END_MS"])
    label = os.environ["LABEL"]

    rows: list[list[str]] = []
    cursor = end
    pages = 0
    while cursor > start and pages < 160:
        batch = fetch_page(cursor, bar)
        if not batch:
            break
        rows.extend(batch)
        oldest = int(batch[-1][0])
        if oldest <= start or oldest >= cursor:
            break
        cursor = oldest
        pages += 1
        time.sleep(0.12)

    clean = [r for r in rows if start <= int(r[0]) <= end and r[8] == "1"]
    clean.sort(key=lambda r: int(r[0]))
    out = Path(f"data/okx_{INST_ID}_{bar}_{label}.csv")
    out.parent.mkdir(exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ["ts", "open", "high", "low", "close", "vol", "volCcy", "volCcyQuote", "confirm"]
        )
        writer.writerows(clean)

    print(f"bar={bar} label={label} pages={pages} rows={len(clean)}")
    if clean:
        print(f"range={clean[0][0]}..{clean[-1][0]}")


if __name__ == "__main__":
    main()
