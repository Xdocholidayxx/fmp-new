"""Congressional trading and financial disclosure endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


# ── Senate ────────────────────────────────────────────────────────────


def senate_latest(
    *, page: int | None = None, limit: int | None = None
) -> list[dict[str, Any]]:
    """Fetch the latest Senate financial disclosures."""
    params: dict[str, str] = {}
    if page is not None:
        params["page"] = str(page)
    if limit is not None:
        params["limit"] = str(limit)
    return get("senate-latest", params)


def senate_trades(symbol: str) -> list[dict[str, Any]]:
    """Fetch Senate trading activity for a specific symbol."""
    return get("senate-trades", {"symbol": symbol})


def senate_trades_by_name(name: str) -> list[dict[str, Any]]:
    """Search Senate trades by senator name."""
    return get("senate-trades-by-name", {"name": name})


# ── House ─────────────────────────────────────────────────────────────


def house_latest(
    *, page: int | None = None, limit: int | None = None
) -> list[dict[str, Any]]:
    """Fetch the latest House financial disclosures."""
    params: dict[str, str] = {}
    if page is not None:
        params["page"] = str(page)
    if limit is not None:
        params["limit"] = str(limit)
    return get("house-latest", params)


def house_trades(symbol: str) -> list[dict[str, Any]]:
    """Fetch House trading activity for a specific symbol."""
    return get("house-trades", {"symbol": symbol})


def house_trades_by_name(name: str) -> list[dict[str, Any]]:
    """Search House trades by representative name."""
    return get("house-trades-by-name", {"name": name})
