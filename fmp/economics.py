"""Economic data endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


def treasury_rates(
    *,
    from_date: str | None = None,
    to_date: str | None = None,
) -> list[dict[str, Any]]:
    """Fetch US Treasury rates across maturities."""
    params: dict[str, str] = {}
    if from_date is not None:
        params["from"] = from_date
    if to_date is not None:
        params["to"] = to_date
    return get("treasury-rates", params)


def economic_indicators(
    name: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
) -> list[dict[str, Any]]:
    """Fetch historical economic indicator data."""
    params: dict[str, str] = {"name": name}
    if from_date is not None:
        params["from"] = from_date
    if to_date is not None:
        params["to"] = to_date
    return get("economic-indicators", params)


def economic_calendar(
    *,
    country: str | None = None,
    from_date: str | None = None,
    to_date: str | None = None,
) -> list[dict[str, Any]]:
    """Fetch upcoming and historical economic calendar events."""
    params: dict[str, str] = {}
    if country is not None:
        params["country"] = country
    if from_date is not None:
        params["from"] = from_date
    if to_date is not None:
        params["to"] = to_date
    return get("economic-calendar", params)


def market_risk_premium() -> list[dict[str, Any]]:
    """Fetch market risk premium data."""
    return get("market-risk-premium")
