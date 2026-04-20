"""Historical price chart endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get

# Valid intraday intervals and their API path segments.
_INTRADAY_INTERVALS = ("1min", "5min", "15min", "30min", "1hour", "4hour")


# ── helpers ───────────────────────────────────────────────────────────


def _date_params(
    from_date: str | None,
    to_date: str | None,
) -> dict[str, str]:
    params: dict[str, str] = {}
    if from_date is not None:
        params["from"] = from_date
    if to_date is not None:
        params["to"] = to_date
    return params


# ── End-of-day charts ────────────────────────────────────────────────


def chart_light(
    symbol: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
) -> list[dict[str, Any]]:
    """Simplified EOD chart — date, price, and volume only."""
    params = {"symbol": symbol, **_date_params(from_date, to_date)}
    return get("historical-price-eod/light", params)


def chart_full(
    symbol: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
) -> list[dict[str, Any]]:
    """Full EOD chart — OHLCV, change, change%, and VWAP."""
    params = {"symbol": symbol, **_date_params(from_date, to_date)}
    return get("historical-price-eod/full", params)


def chart_unadjusted(
    symbol: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
) -> list[dict[str, Any]]:
    """EOD chart without split adjustments."""
    params = {"symbol": symbol, **_date_params(from_date, to_date)}
    return get("historical-price-eod/non-split-adjusted", params)


def chart_dividend_adjusted(
    symbol: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
) -> list[dict[str, Any]]:
    """EOD chart adjusted for dividend payouts."""
    params = {"symbol": symbol, **_date_params(from_date, to_date)}
    return get("historical-price-eod/dividend-adjusted", params)


# ── Intraday charts ──────────────────────────────────────────────────


def chart_intraday(
    symbol: str,
    interval: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
    nonadjusted: bool = False,
) -> list[dict[str, Any]]:
    """Intraday OHLCV chart at the given interval.

    Args:
        symbol: Ticker symbol.
        interval: One of ``"1min"``, ``"5min"``, ``"15min"``,
                  ``"30min"``, ``"1hour"``, ``"4hour"``.
        from_date: Start date (YYYY-MM-DD).
        to_date: End date (YYYY-MM-DD).
        nonadjusted: If ``True``, return non-split-adjusted prices.
    """
    if interval not in _INTRADAY_INTERVALS:
        raise ValueError(
            f"Invalid interval {interval!r}. Must be one of {_INTRADAY_INTERVALS}"
        )
    params: dict[str, str] = {
        "symbol": symbol,
        **_date_params(from_date, to_date),
    }
    if nonadjusted:
        params["nonadjusted"] = "true"
    return get(f"historical-chart/{interval}", params)
