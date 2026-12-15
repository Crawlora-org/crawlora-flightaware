"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class FlightAwareClient(CrawloraClient):
    """Synchronous FlightAware API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-flightaware-python/0.1.0')
        super().__init__(*args, **kwargs)

    def aircraft_flights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-aircraft-flights', params, response_type=response_type, timeout=timeout, headers=headers)

    def aircraft_types(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-aircraft-types', params, response_type=response_type, timeout=timeout, headers=headers)

    def airlines(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-airlines', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-airport', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport_directory(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-airport-directory', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport_info(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-airport-info', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-airport-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def cancellations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-cancellations', params, response_type=response_type, timeout=timeout, headers=headers)

    def delays(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-delays', params, response_type=response_type, timeout=timeout, headers=headers)

    def findflight(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-findflight', params, response_type=response_type, timeout=timeout, headers=headers)

    def fir_boundaries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-fir-boundaries', params, response_type=response_type, timeout=timeout, headers=headers)

    def fleet(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-fleet', params, response_type=response_type, timeout=timeout, headers=headers)

    def flight(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-flight', params, response_type=response_type, timeout=timeout, headers=headers)

    def ifr_routes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-ifr-routes', params, response_type=response_type, timeout=timeout, headers=headers)

    def live_flights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-live-flights', params, response_type=response_type, timeout=timeout, headers=headers)

    def registration(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-registration', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def sigmets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-sigmets', params, response_type=response_type, timeout=timeout, headers=headers)

    def tfrs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-tfrs', params, response_type=response_type, timeout=timeout, headers=headers)

    def vicinity_airports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightaware-vicinity-airports', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncFlightAwareClient(AsyncCrawloraClient):
    """Asynchronous FlightAware API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-flightaware-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def aircraft_flights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-aircraft-flights', params, response_type=response_type, timeout=timeout, headers=headers)

    async def aircraft_types(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-aircraft-types', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airlines(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-airlines', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-airport', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport_directory(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-airport-directory', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport_info(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-airport-info', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-airport-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cancellations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-cancellations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def delays(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-delays', params, response_type=response_type, timeout=timeout, headers=headers)

    async def findflight(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-findflight', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fir_boundaries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-fir-boundaries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fleet(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-fleet', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flight(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-flight', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ifr_routes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-ifr-routes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def live_flights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-live-flights', params, response_type=response_type, timeout=timeout, headers=headers)

    async def registration(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-registration', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sigmets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-sigmets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tfrs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-tfrs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def vicinity_airports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightaware-vicinity-airports', params, response_type=response_type, timeout=timeout, headers=headers)
