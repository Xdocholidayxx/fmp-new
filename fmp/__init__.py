"""Dependency-free Python SDK for the Financial Modeling Prep API."""

__version__ = "0.2.0"

from fmp._config import get_api_key, set_api_key
from fmp._exceptions import FMPError, AuthenticationError, APIError
from fmp.quote import (
    aftermarket_quote,
    aftermarket_trade,
    batch_aftermarket_quote,
    batch_aftermarket_trade,
    batch_quote,
    batch_quote_short,
    quote,
    quote_short,
    stock_price_change,
)
from fmp.charts import (
    chart_dividend_adjusted,
    chart_full,
    chart_intraday,
    chart_light,
    chart_unadjusted,
)
from fmp.congress import (
    house_latest,
    house_trades,
    house_trades_by_name,
    senate_latest,
    senate_trades,
    senate_trades_by_name,
)
from fmp.insider import (
    acquisition_ownership,
    insider_trading_by_reporting_name,
    insider_trading_latest,
    insider_trading_search,
    insider_trading_statistics,
    insider_trading_transaction_types,
)
from fmp.market import exchange_market_hours, sector_performance_snapshot
from fmp.economics import (
    economic_calendar,
    economic_indicators,
    market_risk_premium,
    treasury_rates,
)
from fmp.news import stock_news
from fmp.funds import (
    etf_asset_exposure,
    etf_country_weightings,
    etf_holdings,
    etf_info,
    etf_sector_weightings,
    fund_disclosure,
    fund_disclosure_dates,
    fund_disclosure_holders_latest,
    fund_disclosure_holders_search,
)
from fmp.company import (
    company_notes,
    delisted_companies,
    employee_count,
    executive_compensation,
    executive_compensation_benchmark,
    historical_employee_count,
    historical_market_cap,
    key_executives,
    market_cap,
    market_cap_batch,
    mergers_acquisitions_latest,
    mergers_acquisitions_search,
    profile,
    profile_by_cik,
    shares_float,
    shares_float_all,
    stock_peers,
)

__all__ = [
    # Config
    "set_api_key",
    "get_api_key",
    # Exceptions
    "FMPError",
    "AuthenticationError",
    "APIError",
    # Quotes
    "aftermarket_quote",
    "aftermarket_trade",
    "batch_aftermarket_quote",
    "batch_aftermarket_trade",
    "batch_quote",
    "batch_quote_short",
    "quote",
    "quote_short",
    "stock_price_change",
    # Charts
    "chart_dividend_adjusted",
    "chart_full",
    "chart_intraday",
    "chart_light",
    "chart_unadjusted",
    # Congress
    "house_latest",
    "house_trades",
    "house_trades_by_name",
    "senate_latest",
    "senate_trades",
    "senate_trades_by_name",
    # Company info
    "company_notes",
    "delisted_companies",
    "employee_count",
    "executive_compensation",
    "executive_compensation_benchmark",
    "historical_employee_count",
    "historical_market_cap",
    "key_executives",
    "market_cap",
    "market_cap_batch",
    "mergers_acquisitions_latest",
    "mergers_acquisitions_search",
    "profile",
    "profile_by_cik",
    "shares_float",
    "shares_float_all",
    "stock_peers",
    # Market
    "exchange_market_hours",
    "sector_performance_snapshot",
    # Economics
    "economic_calendar",
    "economic_indicators",
    "market_risk_premium",
    "treasury_rates",
    # News
    "stock_news",
    # ETF & mutual funds
    "etf_asset_exposure",
    "etf_country_weightings",
    "etf_holdings",
    "etf_info",
    "etf_sector_weightings",
    "fund_disclosure",
    "fund_disclosure_dates",
    "fund_disclosure_holders_latest",
    "fund_disclosure_holders_search",
    # Insider trading
    "acquisition_ownership",
    "insider_trading_by_reporting_name",
    "insider_trading_latest",
    "insider_trading_search",
    "insider_trading_statistics",
    "insider_trading_transaction_types",
]
