"""Insider trading endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


def insider_trading_latest(
    *,
    date: str | None = None,
    page: int | None = None,
    limit: int | None = None,
) -> list[dict[str, Any]]:
    """Fetch the latest insider trading activity."""
    params: dict[str, str] = {}
    if date is not None:
        params["date"] = date
    if page is not None:
        params["page"] = str(page)
    if limit is not None:
        params["limit"] = str(limit)
    return get("insider-trading/latest", params)


def insider_trading_search(
    *,
    symbol: str | None = None,
    page: int | None = None,
    limit: int | None = None,
    reporting_cik: str | None = None,
    company_cik: str | None = None,
    transaction_type: str | None = None,
) -> list[dict[str, Any]]:
    """Search insider trading activity by symbol, CIK, or transaction type."""
    params: dict[str, str] = {}
    if symbol is not None:
        params["symbol"] = symbol
    if page is not None:
        params["page"] = str(page)
    if limit is not None:
        params["limit"] = str(limit)
    if reporting_cik is not None:
        params["reportingCik"] = reporting_cik
    if company_cik is not None:
        params["companyCik"] = company_cik
    if transaction_type is not None:
        params["transactionType"] = transaction_type
    return get("insider-trading/search", params)


def insider_trading_by_reporting_name(name: str) -> list[dict[str, Any]]:
    """Search insider trades by reporting name."""
    return get("insider-trading/reporting-name", {"name": name})


def insider_trading_transaction_types() -> list[dict[str, Any]]:
    """Fetch the list of all insider transaction types."""
    return get("insider-trading-transaction-type")


def insider_trading_statistics(symbol: str) -> list[dict[str, Any]]:
    """Fetch insider trading statistics for a specific symbol."""
    return get("insider-trading/statistics", {"symbol": symbol})


def acquisition_ownership(
    symbol: str, *, limit: int | None = None
) -> list[dict[str, Any]]:
    """Fetch beneficial ownership acquisition filings for a symbol."""
    params: dict[str, str] = {"symbol": symbol}
    if limit is not None:
        params["limit"] = str(limit)
    return get("acquisition-of-beneficial-ownership", params)
