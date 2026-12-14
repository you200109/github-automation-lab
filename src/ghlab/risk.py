"""Risk math helpers for trend-following futures trading.

All functions are pure and side-effect free. They are intentionally small so
that every formula can be reviewed and tested in isolation.
"""

from __future__ import annotations

SIDES = {"long", "short"}


def _check_side(side: str) -> str:
    normalized = side.lower()
    if normalized not in SIDES:
        raise ValueError(f"side must be 'long' or 'short', got {side!r}")
    return normalized


def position_size(equity: float, risk_fraction: float, entry: float, stop: float) -> float:
    """Return base quantity so that a stop-out loses ``equity * risk_fraction``.

    For longs the stop must sit below entry, for shorts above entry. The
    function works for any positive price instrument and ignores leverage,
    fees and slippage on purpose (callers can tighten the stop to account for
    costs).
    """
    if equity <= 0:
        raise ValueError("equity must be positive")
    if not 0 < risk_fraction < 1:
        raise ValueError("risk_fraction must be between 0 and 1")
    if entry <= 0 or stop <= 0:
        raise ValueError("entry and stop must be positive")
    if entry == stop:
        raise ValueError("entry and stop must differ")
    return (equity * risk_fraction) / abs(entry - stop)


def activation_price(
    entry: float,
    side: str,
    fee_rate: float,
    target_margin_return: float,
    leverage: float = 1.0,
) -> float:
    """Price at which a trailing stop should be activated, including fees.

    ``fee_rate`` is the one-way fee (e.g. 0.0005 for OKX taker). The round-trip
    fee is therefore ``2 * fee_rate``. ``target_margin_return`` is expressed as
    a fraction of margin (e.g. 0.15 for 15%), so the required price move is
    ``target_margin_return / leverage``.
    """
    side = _check_side(side)
    if entry <= 0 or leverage <= 0:
        raise ValueError("entry and leverage must be positive")
    if fee_rate < 0 or target_margin_return < 0:
        raise ValueError("fee_rate and target_margin_return must be non-negative")
    move = 2 * fee_rate + target_margin_return / leverage
    if move >= 1:
        raise ValueError("fees plus target move must be below 100% of price")
    return entry * (1 + move) if side == "long" else entry * (1 - move)


def trailing_stop(peak: float, side: str, callback_pct: float) -> float:
    """Return the trailing stop price given a favourable extreme ``peak``."""
    side = _check_side(side)
    if peak <= 0:
        raise ValueError("peak must be positive")
    if not 0 < callback_pct < 1:
        raise ValueError("callback_pct must be between 0 and 1")
    return peak * (1 - callback_pct) if side == "long" else peak * (1 + callback_pct)
