"""Market and exchange metadata endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


def exchange_market_hours(exchange: str) -> list[dict[str, Any]]:
    """Fetch trading hours for a specific stock exchange."""
    return get("exchange-market-hours", {"exchange": exchange})
