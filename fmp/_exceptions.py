"""SDK exceptions."""


class FMPError(Exception):
    """Base exception for all FMP SDK errors."""


class AuthenticationError(FMPError):
    """Raised when no API key is configured."""


class APIError(FMPError):
    """Raised when the FMP API returns a non-success response."""

    def __init__(self, status_code: int, message: str) -> None:
        self.status_code = status_code
        super().__init__(f"HTTP {status_code}: {message}")
