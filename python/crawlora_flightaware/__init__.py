"""Typed FlightAware client for the Crawlora hosted API."""

from .platform import FlightAwareClient, AsyncFlightAwareClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FlightAwareClient
AsyncClient = AsyncFlightAwareClient
__version__ = '0.1.0'
DISPLAY_NAME = 'FlightAware'
PLATFORM = 'flightaware'
CONTRACT_REVISION = 'sha256:1a8619be512b60b15d04a70f323d3d84e81c9b3e74c2b9b1501025b49a47a5c3'

__all__ = [
    "FlightAwareClient", "AsyncFlightAwareClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
