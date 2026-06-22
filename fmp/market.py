"""Market and exchange metadata endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


def exchange_market_hours(exchange: str) -> list[dict[str, Any]]:
    """Fetch trading hours for a specific stock exchange."""
    return get("exchange-market-hours", {"exchange": exchange})


def sector_performance_snapshot(
    date: str,
    *,
    exchange: str | None = None,
    sector: str | None = None,
) -> list[dict[str, Any]]:
    """Fetch sector performance for a specific date."""
    params: dict[str, str] = {"date": date}
    if exchange is not None:
        params["exchange"] = exchange
    if sector is not None:
        params["sector"] = sector
    return get("sector-performance-snapshot", params)
