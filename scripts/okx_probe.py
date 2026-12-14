#!/usr/bin/env python3
"""Probe OKX public market-data endpoints from a GitHub-hosted runner."""

import urllib.parse
import urllib.request

BASE = "https://www.okx.com/api/v5"


def get(path: str, params: dict) -> tuple:
    url = BASE + path + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")[:1500]
    except Exception as exc:  # noqa: BLE001
        return "ERR", str(exc)


TESTS = [
    ("/public/time", {}),
    ("/public/instruments", {"instType": "SWAP", "instId": "ETH-USDT-SWAP"}),
    (
        "/public/market-data-history",
        {"instType": "SWAP", "instId": "ETH-USDT-SWAP", "bar": "1m", "date": "20240101"},
    ),
    (
        "/public/market-data-history",
        {"instType": "SWAP", "instId": "ETH-USDT-SWAP", "bar": "1m", "date": "2024-01-01"},
    ),
    ("/public/market-data-history", {"instType": "SWAP", "instId": "ETH-USDT-SWAP", "bar": "1m"}),
    ("/market/history-candles", {"instId": "ETH-USDT-SWAP", "bar": "4H", "limit": "5"}),
    ("/market/history-candles", {"instId": "ETH-USDT-SWAP", "bar": "15m", "limit": "5"}),
    (
        "/market/history-candles",
        {"instId": "ETH-USDT-SWAP", "bar": "15m", "limit": "3", "after": "1600000000000"},
    ),
]

for path, params in TESTS:
    code, body = get(path, params)
    print(f"\n=== {path} {params}\nHTTP {code}\n{body}")
