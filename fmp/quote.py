"""Quote endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


def quote(symbol: str) -> list[dict[str, Any]]:
    """Fetch a full real-time quote for a single symbol."""
    return get("quote", {"symbol": symbol})


def quote_short(symbol: str) -> list[dict[str, Any]]:
    """Fetch a short-form real-time quote (price, change, volume) for a single symbol."""
    return get("quote-short", {"symbol": symbol})


def aftermarket_trade(symbol: str) -> list[dict[str, Any]]:
    """Fetch post-market trade activity for a single symbol."""
    return get("aftermarket-trade", {"symbol": symbol})


def aftermarket_quote(symbol: str) -> list[dict[str, Any]]:
    """Fetch post-market bid/ask quotes for a single symbol."""
    return get("aftermarket-quote", {"symbol": symbol})


def stock_price_change(symbol: str) -> list[dict[str, Any]]:
    """Fetch price change percentages across multiple time windows for a single symbol."""
    return get("stock-price-change", {"symbol": symbol})


def batch_quote(symbols: str | list[str]) -> list[dict[str, Any]]:
    """Fetch full real-time quotes for one or more symbols."""
    if isinstance(symbols, list):
        symbols = ",".join(symbols)
    return get("batch-quote", {"symbols": symbols})


def batch_quote_short(symbols: str | list[str]) -> list[dict[str, Any]]:
    """Fetch short-form real-time quotes for one or more symbols."""
    if isinstance(symbols, list):
        symbols = ",".join(symbols)
    return get("batch-quote-short", {"symbols": symbols})


def batch_aftermarket_trade(symbols: str | list[str]) -> list[dict[str, Any]]:
    """Fetch post-market trade activity for one or more symbols."""
    if isinstance(symbols, list):
        symbols = ",".join(symbols)
    return get("batch-aftermarket-trade", {"symbols": symbols})


def batch_aftermarket_quote(symbols: str | list[str]) -> list[dict[str, Any]]:
    """Fetch post-market bid/ask quotes for one or more symbols."""
    if isinstance(symbols, list):
        symbols = ",".join(symbols)
    return get("batch-aftermarket-quote", {"symbols": symbols})
