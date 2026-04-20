"""Batch quote endpoint."""

from __future__ import annotations

from typing import Any

from fmp._client import get


def batch_quote(symbols: str | list[str]) -> list[dict[str, Any]]:
    """Fetch real-time quotes for one or more symbols.

    Args:
        symbols: A single ticker string (e.g. ``"AAPL"``) or a list of
                 tickers (e.g. ``["AAPL", "MSFT"]``).

    Returns:
        A list of quote dictionaries as returned by the FMP API.
    """
    if isinstance(symbols, list):
        symbols = ",".join(symbols)

    return get("batch-quote", {"symbols": symbols})
