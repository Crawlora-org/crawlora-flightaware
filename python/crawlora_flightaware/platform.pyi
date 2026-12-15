from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelFlightawareFlightAwareResponseDoc = TypedDict('ModelFlightawareFlightAwareResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

FlightawareAircraftFlightsResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareAircraftFlightsParams = TypedDict('FlightawareAircraftFlightsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'aircraft_type': Required[str],
    'offset': NotRequired[str],
    'order': NotRequired[Literal['ident', 'aircrafttype', 'origin', 'destination', 'actualdeparturetime', 'estimatedarrivaltime', 'filed_ete']],
    'sort': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

FlightawareAircraftTypesResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareAircraftTypesParams = TypedDict('FlightawareAircraftTypesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'view': NotRequired[Literal['catalog', 'airborne']],
}, total=False)

FlightawareAirlinesResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareAirlinesParams = TypedDict('FlightawareAirlinesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FlightawareAirportResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareAirportParams = TypedDict('FlightawareAirportParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
}, total=False)

FlightawareAirportDirectoryResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareAirportDirectoryParams = TypedDict('FlightawareAirportDirectoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'state': Required[Literal['AK', 'AL', 'AR', 'AS', 'AZ', 'CA', 'CO', 'CQ', 'CT', 'DC', 'DE', 'FL', 'GA', 'GU', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MQ', 'MS', 'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'PR', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VI', 'VT', 'WA', 'WI', 'WV', 'WY']],
}, total=False)

FlightawareAirportInfoResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareAirportInfoParams = TypedDict('FlightawareAirportInfoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
    'section': NotRequired[Literal['overview', 'weather', 'remarks', 'procedures']],
}, total=False)

FlightawareAirportStatsResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareAirportStatsParams = TypedDict('FlightawareAirportStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'airport': Required[str],
}, total=False)

FlightawareCancellationsResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareCancellationsParams = TypedDict('FlightawareCancellationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['airline', 'origin', 'destination', 'totals']],
    'period': NotRequired[Literal['minus3days', 'minus2days', 'yesterday', 'today', 'tomorrow', 'plus2days']],
    'airport': NotRequired[str],
}, total=False)

FlightawareDelaysResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareDelaysParams = TypedDict('FlightawareDelaysParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'view': NotRequired[Literal['map', 'list']],
}, total=False)

FlightawareFindflightResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareFindflightParams = TypedDict('FlightawareFindflightParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'destination': Required[str],
}, total=False)

FlightawareFirBoundariesResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareFirBoundariesParams = TypedDict('FlightawareFirBoundariesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
}, total=False)

FlightawareFleetResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareFleetParams = TypedDict('FlightawareFleetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'airline': Required[str],
    'view': NotRequired[Literal['airborne', 'cancelled']],
    'offset': NotRequired[str],
    'order': NotRequired[Literal['ident', 'aircrafttype', 'origin', 'destination', 'actualdeparturetime', 'estimatedarrivaltime', 'filed_departuretime']],
    'sort': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

FlightawareFlightResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareFlightParams = TypedDict('FlightawareFlightParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ident': Required[str],
}, total=False)

FlightawareIfrRoutesResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareIfrRoutesParams = TypedDict('FlightawareIfrRoutesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'destination': Required[str],
}, total=False)

FlightawareLiveFlightsResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareLiveFlightsParams = TypedDict('FlightawareLiveFlightsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'aircraft_type': NotRequired[str],
    'airline': NotRequired[str],
    'airport': NotRequired[str],
    'include_track': NotRequired[Literal['true', 'false']],
}, total=False)

FlightawareRegistrationResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareRegistrationParams = TypedDict('FlightawareRegistrationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tail': Required[str],
}, total=False)

FlightawareSearchResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareSearchParams = TypedDict('FlightawareSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': Required[Literal['flight', 'airport', 'registration', 'airline', 'fir']],
    'q': Required[str],
}, total=False)

FlightawareSigmetsResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareSigmetsParams = TypedDict('FlightawareSigmetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['all', 'SIGMET', 'AIRMET']],
}, total=False)

FlightawareTfrsResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareTfrsParams = TypedDict('FlightawareTfrsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FlightawareVicinityAirportsResponse = ModelFlightawareFlightAwareResponseDoc
FlightawareVicinityAirportsParams = TypedDict('FlightawareVicinityAirportsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'min_lon': Required[str],
    'min_lat': Required[str],
    'max_lon': Required[str],
    'max_lat': Required[str],
}, total=False)

class FlightawareGroup:
    @overload
    def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsStreamParams]) -> BinaryIO: ...
    @overload
    def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsTextResponseParams]) -> str: ...
    @overload
    def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsDefaultParams]) -> FlightawareAircraftFlightsResponse: ...
    @overload
    def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesStreamParams]) -> BinaryIO: ...
    @overload
    def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesTextResponseParams]) -> str: ...
    @overload
    def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesDefaultParams]) -> FlightawareAircraftTypesResponse: ...
    @overload
    def airlines(self, **params: Unpack[FlightawareAirlinesStreamParams]) -> BinaryIO: ...
    @overload
    def airlines(self, **params: Unpack[FlightawareAirlinesTextResponseParams]) -> str: ...
    @overload
    def airlines(self, **params: Unpack[FlightawareAirlinesDefaultParams]) -> FlightawareAirlinesResponse: ...
    @overload
    def airport(self, **params: Unpack[FlightawareAirportStreamParams]) -> BinaryIO: ...
    @overload
    def airport(self, **params: Unpack[FlightawareAirportTextResponseParams]) -> str: ...
    @overload
    def airport(self, **params: Unpack[FlightawareAirportDefaultParams]) -> FlightawareAirportResponse: ...
    @overload
    def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryTextResponseParams]) -> str: ...
    @overload
    def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryDefaultParams]) -> FlightawareAirportDirectoryResponse: ...
    @overload
    def airport_info(self, **params: Unpack[FlightawareAirportInfoStreamParams]) -> BinaryIO: ...
    @overload
    def airport_info(self, **params: Unpack[FlightawareAirportInfoTextResponseParams]) -> str: ...
    @overload
    def airport_info(self, **params: Unpack[FlightawareAirportInfoDefaultParams]) -> FlightawareAirportInfoResponse: ...
    @overload
    def airport_stats(self, **params: Unpack[FlightawareAirportStatsStreamParams]) -> BinaryIO: ...
    @overload
    def airport_stats(self, **params: Unpack[FlightawareAirportStatsTextResponseParams]) -> str: ...
    @overload
    def airport_stats(self, **params: Unpack[FlightawareAirportStatsDefaultParams]) -> FlightawareAirportStatsResponse: ...
    @overload
    def cancellations(self, **params: Unpack[FlightawareCancellationsStreamParams]) -> BinaryIO: ...
    @overload
    def cancellations(self, **params: Unpack[FlightawareCancellationsTextResponseParams]) -> str: ...
    @overload
    def cancellations(self, **params: Unpack[FlightawareCancellationsDefaultParams]) -> FlightawareCancellationsResponse: ...
    @overload
    def delays(self, **params: Unpack[FlightawareDelaysStreamParams]) -> BinaryIO: ...
    @overload
    def delays(self, **params: Unpack[FlightawareDelaysTextResponseParams]) -> str: ...
    @overload
    def delays(self, **params: Unpack[FlightawareDelaysDefaultParams]) -> FlightawareDelaysResponse: ...
    @overload
    def findflight(self, **params: Unpack[FlightawareFindflightStreamParams]) -> BinaryIO: ...
    @overload
    def findflight(self, **params: Unpack[FlightawareFindflightTextResponseParams]) -> str: ...
    @overload
    def findflight(self, **params: Unpack[FlightawareFindflightDefaultParams]) -> FlightawareFindflightResponse: ...
    @overload
    def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesStreamParams]) -> BinaryIO: ...
    @overload
    def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesTextResponseParams]) -> str: ...
    @overload
    def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesDefaultParams]) -> FlightawareFirBoundariesResponse: ...
    @overload
    def fleet(self, **params: Unpack[FlightawareFleetStreamParams]) -> BinaryIO: ...
    @overload
    def fleet(self, **params: Unpack[FlightawareFleetTextResponseParams]) -> str: ...
    @overload
    def fleet(self, **params: Unpack[FlightawareFleetDefaultParams]) -> FlightawareFleetResponse: ...
    @overload
    def flight(self, **params: Unpack[FlightawareFlightStreamParams]) -> BinaryIO: ...
    @overload
    def flight(self, **params: Unpack[FlightawareFlightTextResponseParams]) -> str: ...
    @overload
    def flight(self, **params: Unpack[FlightawareFlightDefaultParams]) -> FlightawareFlightResponse: ...
    @overload
    def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesStreamParams]) -> BinaryIO: ...
    @overload
    def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesTextResponseParams]) -> str: ...
    @overload
    def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesDefaultParams]) -> FlightawareIfrRoutesResponse: ...
    @overload
    def live_flights(self, **params: Unpack[FlightawareLiveFlightsStreamParams]) -> BinaryIO: ...
    @overload
    def live_flights(self, **params: Unpack[FlightawareLiveFlightsTextResponseParams]) -> str: ...
    @overload
    def live_flights(self, **params: Unpack[FlightawareLiveFlightsDefaultParams]) -> FlightawareLiveFlightsResponse: ...
    @overload
    def registration(self, **params: Unpack[FlightawareRegistrationStreamParams]) -> BinaryIO: ...
    @overload
    def registration(self, **params: Unpack[FlightawareRegistrationTextResponseParams]) -> str: ...
    @overload
    def registration(self, **params: Unpack[FlightawareRegistrationDefaultParams]) -> FlightawareRegistrationResponse: ...
    @overload
    def search(self, **params: Unpack[FlightawareSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[FlightawareSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[FlightawareSearchDefaultParams]) -> FlightawareSearchResponse: ...
    @overload
    def sigmets(self, **params: Unpack[FlightawareSigmetsStreamParams]) -> BinaryIO: ...
    @overload
    def sigmets(self, **params: Unpack[FlightawareSigmetsTextResponseParams]) -> str: ...
    @overload
    def sigmets(self, **params: Unpack[FlightawareSigmetsDefaultParams]) -> FlightawareSigmetsResponse: ...
    @overload
    def tfrs(self, **params: Unpack[FlightawareTfrsStreamParams]) -> BinaryIO: ...
    @overload
    def tfrs(self, **params: Unpack[FlightawareTfrsTextResponseParams]) -> str: ...
    @overload
    def tfrs(self, **params: Unpack[FlightawareTfrsDefaultParams]) -> FlightawareTfrsResponse: ...
    @overload
    def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsStreamParams]) -> BinaryIO: ...
    @overload
    def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsTextResponseParams]) -> str: ...
    @overload
    def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsDefaultParams]) -> FlightawareVicinityAirportsResponse: ...

OperationId = Literal[
    'flightaware-aircraft-flights',
    'flightaware-aircraft-types',
    'flightaware-airlines',
    'flightaware-airport',
    'flightaware-airport-directory',
    'flightaware-airport-info',
    'flightaware-airport-stats',
    'flightaware-cancellations',
    'flightaware-delays',
    'flightaware-findflight',
    'flightaware-fir-boundaries',
    'flightaware-fleet',
    'flightaware-flight',
    'flightaware-ifr-routes',
    'flightaware-live-flights',
    'flightaware-registration',
    'flightaware-search',
    'flightaware-sigmets',
    'flightaware-tfrs',
    'flightaware-vicinity-airports',
]

class CrawloraClient:
    flightaware: FlightawareGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-aircraft-flights'],
        params: FlightawareAircraftFlightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAircraftFlightsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-aircraft-types'],
        params: FlightawareAircraftTypesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAircraftTypesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-airlines'],
        params: FlightawareAirlinesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirlinesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-airport'],
        params: FlightawareAirportParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirportResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-airport-directory'],
        params: FlightawareAirportDirectoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirportDirectoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-airport-info'],
        params: FlightawareAirportInfoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirportInfoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-airport-stats'],
        params: FlightawareAirportStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirportStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-cancellations'],
        params: FlightawareCancellationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareCancellationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-delays'],
        params: FlightawareDelaysParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareDelaysResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-findflight'],
        params: FlightawareFindflightParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareFindflightResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-fir-boundaries'],
        params: FlightawareFirBoundariesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareFirBoundariesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-fleet'],
        params: FlightawareFleetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareFleetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-flight'],
        params: FlightawareFlightParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareFlightResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-ifr-routes'],
        params: FlightawareIfrRoutesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareIfrRoutesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-live-flights'],
        params: FlightawareLiveFlightsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareLiveFlightsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-registration'],
        params: FlightawareRegistrationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareRegistrationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-search'],
        params: FlightawareSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-sigmets'],
        params: FlightawareSigmetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareSigmetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-tfrs'],
        params: FlightawareTfrsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareTfrsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightaware-vicinity-airports'],
        params: FlightawareVicinityAirportsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareVicinityAirportsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-aircraft-flights'],
        params: FlightawareAircraftFlightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAircraftFlightsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-aircraft-types'],
        params: FlightawareAircraftTypesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAircraftTypesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-airlines'],
        params: FlightawareAirlinesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirlinesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-airport'],
        params: FlightawareAirportParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirportResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-airport-directory'],
        params: FlightawareAirportDirectoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirportDirectoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-airport-info'],
        params: FlightawareAirportInfoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirportInfoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-airport-stats'],
        params: FlightawareAirportStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareAirportStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-cancellations'],
        params: FlightawareCancellationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareCancellationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-delays'],
        params: FlightawareDelaysParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareDelaysResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-findflight'],
        params: FlightawareFindflightParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareFindflightResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-fir-boundaries'],
        params: FlightawareFirBoundariesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareFirBoundariesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-fleet'],
        params: FlightawareFleetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareFleetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-flight'],
        params: FlightawareFlightParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareFlightResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-ifr-routes'],
        params: FlightawareIfrRoutesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareIfrRoutesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-live-flights'],
        params: FlightawareLiveFlightsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareLiveFlightsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-registration'],
        params: FlightawareRegistrationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareRegistrationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-search'],
        params: FlightawareSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-sigmets'],
        params: FlightawareSigmetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareSigmetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-tfrs'],
        params: FlightawareTfrsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareTfrsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightaware-vicinity-airports'],
        params: FlightawareVicinityAirportsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FlightawareVicinityAirportsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class FlightAwareClient(CrawloraClient):
    def __enter__(self) -> FlightAwareClient: ...
    @overload
    def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsStreamParams]) -> BinaryIO: ...
    @overload
    def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsTextResponseParams]) -> str: ...
    @overload
    def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsDefaultParams]) -> FlightawareAircraftFlightsResponse: ...
    @overload
    def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesStreamParams]) -> BinaryIO: ...
    @overload
    def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesTextResponseParams]) -> str: ...
    @overload
    def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesDefaultParams]) -> FlightawareAircraftTypesResponse: ...
    @overload
    def airlines(self, **params: Unpack[FlightawareAirlinesStreamParams]) -> BinaryIO: ...
    @overload
    def airlines(self, **params: Unpack[FlightawareAirlinesTextResponseParams]) -> str: ...
    @overload
    def airlines(self, **params: Unpack[FlightawareAirlinesDefaultParams]) -> FlightawareAirlinesResponse: ...
    @overload
    def airport(self, **params: Unpack[FlightawareAirportStreamParams]) -> BinaryIO: ...
    @overload
    def airport(self, **params: Unpack[FlightawareAirportTextResponseParams]) -> str: ...
    @overload
    def airport(self, **params: Unpack[FlightawareAirportDefaultParams]) -> FlightawareAirportResponse: ...
    @overload
    def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryTextResponseParams]) -> str: ...
    @overload
    def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryDefaultParams]) -> FlightawareAirportDirectoryResponse: ...
    @overload
    def airport_info(self, **params: Unpack[FlightawareAirportInfoStreamParams]) -> BinaryIO: ...
    @overload
    def airport_info(self, **params: Unpack[FlightawareAirportInfoTextResponseParams]) -> str: ...
    @overload
    def airport_info(self, **params: Unpack[FlightawareAirportInfoDefaultParams]) -> FlightawareAirportInfoResponse: ...
    @overload
    def airport_stats(self, **params: Unpack[FlightawareAirportStatsStreamParams]) -> BinaryIO: ...
    @overload
    def airport_stats(self, **params: Unpack[FlightawareAirportStatsTextResponseParams]) -> str: ...
    @overload
    def airport_stats(self, **params: Unpack[FlightawareAirportStatsDefaultParams]) -> FlightawareAirportStatsResponse: ...
    @overload
    def cancellations(self, **params: Unpack[FlightawareCancellationsStreamParams]) -> BinaryIO: ...
    @overload
    def cancellations(self, **params: Unpack[FlightawareCancellationsTextResponseParams]) -> str: ...
    @overload
    def cancellations(self, **params: Unpack[FlightawareCancellationsDefaultParams]) -> FlightawareCancellationsResponse: ...
    @overload
    def delays(self, **params: Unpack[FlightawareDelaysStreamParams]) -> BinaryIO: ...
    @overload
    def delays(self, **params: Unpack[FlightawareDelaysTextResponseParams]) -> str: ...
    @overload
    def delays(self, **params: Unpack[FlightawareDelaysDefaultParams]) -> FlightawareDelaysResponse: ...
    @overload
    def findflight(self, **params: Unpack[FlightawareFindflightStreamParams]) -> BinaryIO: ...
    @overload
    def findflight(self, **params: Unpack[FlightawareFindflightTextResponseParams]) -> str: ...
    @overload
    def findflight(self, **params: Unpack[FlightawareFindflightDefaultParams]) -> FlightawareFindflightResponse: ...
    @overload
    def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesStreamParams]) -> BinaryIO: ...
    @overload
    def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesTextResponseParams]) -> str: ...
    @overload
    def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesDefaultParams]) -> FlightawareFirBoundariesResponse: ...
    @overload
    def fleet(self, **params: Unpack[FlightawareFleetStreamParams]) -> BinaryIO: ...
    @overload
    def fleet(self, **params: Unpack[FlightawareFleetTextResponseParams]) -> str: ...
    @overload
    def fleet(self, **params: Unpack[FlightawareFleetDefaultParams]) -> FlightawareFleetResponse: ...
    @overload
    def flight(self, **params: Unpack[FlightawareFlightStreamParams]) -> BinaryIO: ...
    @overload
    def flight(self, **params: Unpack[FlightawareFlightTextResponseParams]) -> str: ...
    @overload
    def flight(self, **params: Unpack[FlightawareFlightDefaultParams]) -> FlightawareFlightResponse: ...
    @overload
    def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesStreamParams]) -> BinaryIO: ...
    @overload
    def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesTextResponseParams]) -> str: ...
    @overload
    def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesDefaultParams]) -> FlightawareIfrRoutesResponse: ...
    @overload
    def live_flights(self, **params: Unpack[FlightawareLiveFlightsStreamParams]) -> BinaryIO: ...
    @overload
    def live_flights(self, **params: Unpack[FlightawareLiveFlightsTextResponseParams]) -> str: ...
    @overload
    def live_flights(self, **params: Unpack[FlightawareLiveFlightsDefaultParams]) -> FlightawareLiveFlightsResponse: ...
    @overload
    def registration(self, **params: Unpack[FlightawareRegistrationStreamParams]) -> BinaryIO: ...
    @overload
    def registration(self, **params: Unpack[FlightawareRegistrationTextResponseParams]) -> str: ...
    @overload
    def registration(self, **params: Unpack[FlightawareRegistrationDefaultParams]) -> FlightawareRegistrationResponse: ...
    @overload
    def search(self, **params: Unpack[FlightawareSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[FlightawareSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[FlightawareSearchDefaultParams]) -> FlightawareSearchResponse: ...
    @overload
    def sigmets(self, **params: Unpack[FlightawareSigmetsStreamParams]) -> BinaryIO: ...
    @overload
    def sigmets(self, **params: Unpack[FlightawareSigmetsTextResponseParams]) -> str: ...
    @overload
    def sigmets(self, **params: Unpack[FlightawareSigmetsDefaultParams]) -> FlightawareSigmetsResponse: ...
    @overload
    def tfrs(self, **params: Unpack[FlightawareTfrsStreamParams]) -> BinaryIO: ...
    @overload
    def tfrs(self, **params: Unpack[FlightawareTfrsTextResponseParams]) -> str: ...
    @overload
    def tfrs(self, **params: Unpack[FlightawareTfrsDefaultParams]) -> FlightawareTfrsResponse: ...
    @overload
    def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsStreamParams]) -> BinaryIO: ...
    @overload
    def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsTextResponseParams]) -> str: ...
    @overload
    def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsDefaultParams]) -> FlightawareVicinityAirportsResponse: ...

class AsyncFlightAwareClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncFlightAwareClient: ...
    flightaware: _AsyncFlightawareGroup
    @overload
    async def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsTextResponseParams]) -> str: ...
    @overload
    async def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsDefaultParams]) -> FlightawareAircraftFlightsResponse: ...
    @overload
    async def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesStreamParams]) -> BinaryIO: ...
    @overload
    async def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesTextResponseParams]) -> str: ...
    @overload
    async def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesDefaultParams]) -> FlightawareAircraftTypesResponse: ...
    @overload
    async def airlines(self, **params: Unpack[FlightawareAirlinesStreamParams]) -> BinaryIO: ...
    @overload
    async def airlines(self, **params: Unpack[FlightawareAirlinesTextResponseParams]) -> str: ...
    @overload
    async def airlines(self, **params: Unpack[FlightawareAirlinesDefaultParams]) -> FlightawareAirlinesResponse: ...
    @overload
    async def airport(self, **params: Unpack[FlightawareAirportStreamParams]) -> BinaryIO: ...
    @overload
    async def airport(self, **params: Unpack[FlightawareAirportTextResponseParams]) -> str: ...
    @overload
    async def airport(self, **params: Unpack[FlightawareAirportDefaultParams]) -> FlightawareAirportResponse: ...
    @overload
    async def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryTextResponseParams]) -> str: ...
    @overload
    async def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryDefaultParams]) -> FlightawareAirportDirectoryResponse: ...
    @overload
    async def airport_info(self, **params: Unpack[FlightawareAirportInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_info(self, **params: Unpack[FlightawareAirportInfoTextResponseParams]) -> str: ...
    @overload
    async def airport_info(self, **params: Unpack[FlightawareAirportInfoDefaultParams]) -> FlightawareAirportInfoResponse: ...
    @overload
    async def airport_stats(self, **params: Unpack[FlightawareAirportStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_stats(self, **params: Unpack[FlightawareAirportStatsTextResponseParams]) -> str: ...
    @overload
    async def airport_stats(self, **params: Unpack[FlightawareAirportStatsDefaultParams]) -> FlightawareAirportStatsResponse: ...
    @overload
    async def cancellations(self, **params: Unpack[FlightawareCancellationsStreamParams]) -> BinaryIO: ...
    @overload
    async def cancellations(self, **params: Unpack[FlightawareCancellationsTextResponseParams]) -> str: ...
    @overload
    async def cancellations(self, **params: Unpack[FlightawareCancellationsDefaultParams]) -> FlightawareCancellationsResponse: ...
    @overload
    async def delays(self, **params: Unpack[FlightawareDelaysStreamParams]) -> BinaryIO: ...
    @overload
    async def delays(self, **params: Unpack[FlightawareDelaysTextResponseParams]) -> str: ...
    @overload
    async def delays(self, **params: Unpack[FlightawareDelaysDefaultParams]) -> FlightawareDelaysResponse: ...
    @overload
    async def findflight(self, **params: Unpack[FlightawareFindflightStreamParams]) -> BinaryIO: ...
    @overload
    async def findflight(self, **params: Unpack[FlightawareFindflightTextResponseParams]) -> str: ...
    @overload
    async def findflight(self, **params: Unpack[FlightawareFindflightDefaultParams]) -> FlightawareFindflightResponse: ...
    @overload
    async def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesStreamParams]) -> BinaryIO: ...
    @overload
    async def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesTextResponseParams]) -> str: ...
    @overload
    async def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesDefaultParams]) -> FlightawareFirBoundariesResponse: ...
    @overload
    async def fleet(self, **params: Unpack[FlightawareFleetStreamParams]) -> BinaryIO: ...
    @overload
    async def fleet(self, **params: Unpack[FlightawareFleetTextResponseParams]) -> str: ...
    @overload
    async def fleet(self, **params: Unpack[FlightawareFleetDefaultParams]) -> FlightawareFleetResponse: ...
    @overload
    async def flight(self, **params: Unpack[FlightawareFlightStreamParams]) -> BinaryIO: ...
    @overload
    async def flight(self, **params: Unpack[FlightawareFlightTextResponseParams]) -> str: ...
    @overload
    async def flight(self, **params: Unpack[FlightawareFlightDefaultParams]) -> FlightawareFlightResponse: ...
    @overload
    async def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesStreamParams]) -> BinaryIO: ...
    @overload
    async def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesTextResponseParams]) -> str: ...
    @overload
    async def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesDefaultParams]) -> FlightawareIfrRoutesResponse: ...
    @overload
    async def live_flights(self, **params: Unpack[FlightawareLiveFlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def live_flights(self, **params: Unpack[FlightawareLiveFlightsTextResponseParams]) -> str: ...
    @overload
    async def live_flights(self, **params: Unpack[FlightawareLiveFlightsDefaultParams]) -> FlightawareLiveFlightsResponse: ...
    @overload
    async def registration(self, **params: Unpack[FlightawareRegistrationStreamParams]) -> BinaryIO: ...
    @overload
    async def registration(self, **params: Unpack[FlightawareRegistrationTextResponseParams]) -> str: ...
    @overload
    async def registration(self, **params: Unpack[FlightawareRegistrationDefaultParams]) -> FlightawareRegistrationResponse: ...
    @overload
    async def search(self, **params: Unpack[FlightawareSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[FlightawareSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[FlightawareSearchDefaultParams]) -> FlightawareSearchResponse: ...
    @overload
    async def sigmets(self, **params: Unpack[FlightawareSigmetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sigmets(self, **params: Unpack[FlightawareSigmetsTextResponseParams]) -> str: ...
    @overload
    async def sigmets(self, **params: Unpack[FlightawareSigmetsDefaultParams]) -> FlightawareSigmetsResponse: ...
    @overload
    async def tfrs(self, **params: Unpack[FlightawareTfrsStreamParams]) -> BinaryIO: ...
    @overload
    async def tfrs(self, **params: Unpack[FlightawareTfrsTextResponseParams]) -> str: ...
    @overload
    async def tfrs(self, **params: Unpack[FlightawareTfrsDefaultParams]) -> FlightawareTfrsResponse: ...
    @overload
    async def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsStreamParams]) -> BinaryIO: ...
    @overload
    async def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsTextResponseParams]) -> str: ...
    @overload
    async def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsDefaultParams]) -> FlightawareVicinityAirportsResponse: ...

class _AsyncFlightawareGroup:
    @overload
    async def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsTextResponseParams]) -> str: ...
    @overload
    async def aircraft_flights(self, **params: Unpack[FlightawareAircraftFlightsDefaultParams]) -> FlightawareAircraftFlightsResponse: ...
    @overload
    async def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesStreamParams]) -> BinaryIO: ...
    @overload
    async def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesTextResponseParams]) -> str: ...
    @overload
    async def aircraft_types(self, **params: Unpack[FlightawareAircraftTypesDefaultParams]) -> FlightawareAircraftTypesResponse: ...
    @overload
    async def airlines(self, **params: Unpack[FlightawareAirlinesStreamParams]) -> BinaryIO: ...
    @overload
    async def airlines(self, **params: Unpack[FlightawareAirlinesTextResponseParams]) -> str: ...
    @overload
    async def airlines(self, **params: Unpack[FlightawareAirlinesDefaultParams]) -> FlightawareAirlinesResponse: ...
    @overload
    async def airport(self, **params: Unpack[FlightawareAirportStreamParams]) -> BinaryIO: ...
    @overload
    async def airport(self, **params: Unpack[FlightawareAirportTextResponseParams]) -> str: ...
    @overload
    async def airport(self, **params: Unpack[FlightawareAirportDefaultParams]) -> FlightawareAirportResponse: ...
    @overload
    async def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryTextResponseParams]) -> str: ...
    @overload
    async def airport_directory(self, **params: Unpack[FlightawareAirportDirectoryDefaultParams]) -> FlightawareAirportDirectoryResponse: ...
    @overload
    async def airport_info(self, **params: Unpack[FlightawareAirportInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_info(self, **params: Unpack[FlightawareAirportInfoTextResponseParams]) -> str: ...
    @overload
    async def airport_info(self, **params: Unpack[FlightawareAirportInfoDefaultParams]) -> FlightawareAirportInfoResponse: ...
    @overload
    async def airport_stats(self, **params: Unpack[FlightawareAirportStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_stats(self, **params: Unpack[FlightawareAirportStatsTextResponseParams]) -> str: ...
    @overload
    async def airport_stats(self, **params: Unpack[FlightawareAirportStatsDefaultParams]) -> FlightawareAirportStatsResponse: ...
    @overload
    async def cancellations(self, **params: Unpack[FlightawareCancellationsStreamParams]) -> BinaryIO: ...
    @overload
    async def cancellations(self, **params: Unpack[FlightawareCancellationsTextResponseParams]) -> str: ...
    @overload
    async def cancellations(self, **params: Unpack[FlightawareCancellationsDefaultParams]) -> FlightawareCancellationsResponse: ...
    @overload
    async def delays(self, **params: Unpack[FlightawareDelaysStreamParams]) -> BinaryIO: ...
    @overload
    async def delays(self, **params: Unpack[FlightawareDelaysTextResponseParams]) -> str: ...
    @overload
    async def delays(self, **params: Unpack[FlightawareDelaysDefaultParams]) -> FlightawareDelaysResponse: ...
    @overload
    async def findflight(self, **params: Unpack[FlightawareFindflightStreamParams]) -> BinaryIO: ...
    @overload
    async def findflight(self, **params: Unpack[FlightawareFindflightTextResponseParams]) -> str: ...
    @overload
    async def findflight(self, **params: Unpack[FlightawareFindflightDefaultParams]) -> FlightawareFindflightResponse: ...
    @overload
    async def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesStreamParams]) -> BinaryIO: ...
    @overload
    async def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesTextResponseParams]) -> str: ...
    @overload
    async def fir_boundaries(self, **params: Unpack[FlightawareFirBoundariesDefaultParams]) -> FlightawareFirBoundariesResponse: ...
    @overload
    async def fleet(self, **params: Unpack[FlightawareFleetStreamParams]) -> BinaryIO: ...
    @overload
    async def fleet(self, **params: Unpack[FlightawareFleetTextResponseParams]) -> str: ...
    @overload
    async def fleet(self, **params: Unpack[FlightawareFleetDefaultParams]) -> FlightawareFleetResponse: ...
    @overload
    async def flight(self, **params: Unpack[FlightawareFlightStreamParams]) -> BinaryIO: ...
    @overload
    async def flight(self, **params: Unpack[FlightawareFlightTextResponseParams]) -> str: ...
    @overload
    async def flight(self, **params: Unpack[FlightawareFlightDefaultParams]) -> FlightawareFlightResponse: ...
    @overload
    async def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesStreamParams]) -> BinaryIO: ...
    @overload
    async def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesTextResponseParams]) -> str: ...
    @overload
    async def ifr_routes(self, **params: Unpack[FlightawareIfrRoutesDefaultParams]) -> FlightawareIfrRoutesResponse: ...
    @overload
    async def live_flights(self, **params: Unpack[FlightawareLiveFlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def live_flights(self, **params: Unpack[FlightawareLiveFlightsTextResponseParams]) -> str: ...
    @overload
    async def live_flights(self, **params: Unpack[FlightawareLiveFlightsDefaultParams]) -> FlightawareLiveFlightsResponse: ...
    @overload
    async def registration(self, **params: Unpack[FlightawareRegistrationStreamParams]) -> BinaryIO: ...
    @overload
    async def registration(self, **params: Unpack[FlightawareRegistrationTextResponseParams]) -> str: ...
    @overload
    async def registration(self, **params: Unpack[FlightawareRegistrationDefaultParams]) -> FlightawareRegistrationResponse: ...
    @overload
    async def search(self, **params: Unpack[FlightawareSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[FlightawareSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[FlightawareSearchDefaultParams]) -> FlightawareSearchResponse: ...
    @overload
    async def sigmets(self, **params: Unpack[FlightawareSigmetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sigmets(self, **params: Unpack[FlightawareSigmetsTextResponseParams]) -> str: ...
    @overload
    async def sigmets(self, **params: Unpack[FlightawareSigmetsDefaultParams]) -> FlightawareSigmetsResponse: ...
    @overload
    async def tfrs(self, **params: Unpack[FlightawareTfrsStreamParams]) -> BinaryIO: ...
    @overload
    async def tfrs(self, **params: Unpack[FlightawareTfrsTextResponseParams]) -> str: ...
    @overload
    async def tfrs(self, **params: Unpack[FlightawareTfrsDefaultParams]) -> FlightawareTfrsResponse: ...
    @overload
    async def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsStreamParams]) -> BinaryIO: ...
    @overload
    async def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsTextResponseParams]) -> str: ...
    @overload
    async def vicinity_airports(self, **params: Unpack[FlightawareVicinityAirportsDefaultParams]) -> FlightawareVicinityAirportsResponse: ...

FlightawareAircraftFlightsDefaultParams = TypedDict('FlightawareAircraftFlightsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'aircraft_type': Required[str],
    'offset': NotRequired[str],
    'order': NotRequired[Literal['ident', 'aircrafttype', 'origin', 'destination', 'actualdeparturetime', 'estimatedarrivaltime', 'filed_ete']],
    'sort': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

FlightawareAircraftFlightsTextResponseParams = TypedDict('FlightawareAircraftFlightsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'aircraft_type': Required[str],
    'offset': NotRequired[str],
    'order': NotRequired[Literal['ident', 'aircrafttype', 'origin', 'destination', 'actualdeparturetime', 'estimatedarrivaltime', 'filed_ete']],
    'sort': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

FlightawareAircraftFlightsStreamParams = TypedDict('FlightawareAircraftFlightsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'aircraft_type': Required[str],
    'offset': NotRequired[str],
    'order': NotRequired[Literal['ident', 'aircrafttype', 'origin', 'destination', 'actualdeparturetime', 'estimatedarrivaltime', 'filed_ete']],
    'sort': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

FlightawareAircraftTypesDefaultParams = TypedDict('FlightawareAircraftTypesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'view': NotRequired[Literal['catalog', 'airborne']],
}, total=False)

FlightawareAircraftTypesTextResponseParams = TypedDict('FlightawareAircraftTypesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'view': NotRequired[Literal['catalog', 'airborne']],
}, total=False)

FlightawareAircraftTypesStreamParams = TypedDict('FlightawareAircraftTypesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'view': NotRequired[Literal['catalog', 'airborne']],
}, total=False)

FlightawareAirlinesDefaultParams = TypedDict('FlightawareAirlinesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FlightawareAirlinesTextResponseParams = TypedDict('FlightawareAirlinesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FlightawareAirlinesStreamParams = TypedDict('FlightawareAirlinesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FlightawareAirportDefaultParams = TypedDict('FlightawareAirportDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
}, total=False)

FlightawareAirportTextResponseParams = TypedDict('FlightawareAirportTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
}, total=False)

FlightawareAirportStreamParams = TypedDict('FlightawareAirportStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
}, total=False)

FlightawareAirportDirectoryDefaultParams = TypedDict('FlightawareAirportDirectoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'state': Required[Literal['AK', 'AL', 'AR', 'AS', 'AZ', 'CA', 'CO', 'CQ', 'CT', 'DC', 'DE', 'FL', 'GA', 'GU', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MQ', 'MS', 'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'PR', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VI', 'VT', 'WA', 'WI', 'WV', 'WY']],
}, total=False)

FlightawareAirportDirectoryTextResponseParams = TypedDict('FlightawareAirportDirectoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'state': Required[Literal['AK', 'AL', 'AR', 'AS', 'AZ', 'CA', 'CO', 'CQ', 'CT', 'DC', 'DE', 'FL', 'GA', 'GU', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MQ', 'MS', 'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'PR', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VI', 'VT', 'WA', 'WI', 'WV', 'WY']],
}, total=False)

FlightawareAirportDirectoryStreamParams = TypedDict('FlightawareAirportDirectoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'state': Required[Literal['AK', 'AL', 'AR', 'AS', 'AZ', 'CA', 'CO', 'CQ', 'CT', 'DC', 'DE', 'FL', 'GA', 'GU', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MQ', 'MS', 'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'PR', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VI', 'VT', 'WA', 'WI', 'WV', 'WY']],
}, total=False)

FlightawareAirportInfoDefaultParams = TypedDict('FlightawareAirportInfoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
    'section': NotRequired[Literal['overview', 'weather', 'remarks', 'procedures']],
}, total=False)

FlightawareAirportInfoTextResponseParams = TypedDict('FlightawareAirportInfoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
    'section': NotRequired[Literal['overview', 'weather', 'remarks', 'procedures']],
}, total=False)

FlightawareAirportInfoStreamParams = TypedDict('FlightawareAirportInfoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
    'section': NotRequired[Literal['overview', 'weather', 'remarks', 'procedures']],
}, total=False)

FlightawareAirportStatsDefaultParams = TypedDict('FlightawareAirportStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'airport': Required[str],
}, total=False)

FlightawareAirportStatsTextResponseParams = TypedDict('FlightawareAirportStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'airport': Required[str],
}, total=False)

FlightawareAirportStatsStreamParams = TypedDict('FlightawareAirportStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'airport': Required[str],
}, total=False)

FlightawareCancellationsDefaultParams = TypedDict('FlightawareCancellationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['airline', 'origin', 'destination', 'totals']],
    'period': NotRequired[Literal['minus3days', 'minus2days', 'yesterday', 'today', 'tomorrow', 'plus2days']],
    'airport': NotRequired[str],
}, total=False)

FlightawareCancellationsTextResponseParams = TypedDict('FlightawareCancellationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['airline', 'origin', 'destination', 'totals']],
    'period': NotRequired[Literal['minus3days', 'minus2days', 'yesterday', 'today', 'tomorrow', 'plus2days']],
    'airport': NotRequired[str],
}, total=False)

FlightawareCancellationsStreamParams = TypedDict('FlightawareCancellationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['airline', 'origin', 'destination', 'totals']],
    'period': NotRequired[Literal['minus3days', 'minus2days', 'yesterday', 'today', 'tomorrow', 'plus2days']],
    'airport': NotRequired[str],
}, total=False)

FlightawareDelaysDefaultParams = TypedDict('FlightawareDelaysDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'view': NotRequired[Literal['map', 'list']],
}, total=False)

FlightawareDelaysTextResponseParams = TypedDict('FlightawareDelaysTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'view': NotRequired[Literal['map', 'list']],
}, total=False)

FlightawareDelaysStreamParams = TypedDict('FlightawareDelaysStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'view': NotRequired[Literal['map', 'list']],
}, total=False)

FlightawareFindflightDefaultParams = TypedDict('FlightawareFindflightDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'destination': Required[str],
}, total=False)

FlightawareFindflightTextResponseParams = TypedDict('FlightawareFindflightTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'destination': Required[str],
}, total=False)

FlightawareFindflightStreamParams = TypedDict('FlightawareFindflightStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'destination': Required[str],
}, total=False)

FlightawareFirBoundariesDefaultParams = TypedDict('FlightawareFirBoundariesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
}, total=False)

FlightawareFirBoundariesTextResponseParams = TypedDict('FlightawareFirBoundariesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
}, total=False)

FlightawareFirBoundariesStreamParams = TypedDict('FlightawareFirBoundariesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
}, total=False)

FlightawareFleetDefaultParams = TypedDict('FlightawareFleetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'airline': Required[str],
    'view': NotRequired[Literal['airborne', 'cancelled']],
    'offset': NotRequired[str],
    'order': NotRequired[Literal['ident', 'aircrafttype', 'origin', 'destination', 'actualdeparturetime', 'estimatedarrivaltime', 'filed_departuretime']],
    'sort': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

FlightawareFleetTextResponseParams = TypedDict('FlightawareFleetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'airline': Required[str],
    'view': NotRequired[Literal['airborne', 'cancelled']],
    'offset': NotRequired[str],
    'order': NotRequired[Literal['ident', 'aircrafttype', 'origin', 'destination', 'actualdeparturetime', 'estimatedarrivaltime', 'filed_departuretime']],
    'sort': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

FlightawareFleetStreamParams = TypedDict('FlightawareFleetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'airline': Required[str],
    'view': NotRequired[Literal['airborne', 'cancelled']],
    'offset': NotRequired[str],
    'order': NotRequired[Literal['ident', 'aircrafttype', 'origin', 'destination', 'actualdeparturetime', 'estimatedarrivaltime', 'filed_departuretime']],
    'sort': NotRequired[Literal['ASC', 'DESC']],
}, total=False)

FlightawareFlightDefaultParams = TypedDict('FlightawareFlightDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ident': Required[str],
}, total=False)

FlightawareFlightTextResponseParams = TypedDict('FlightawareFlightTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ident': Required[str],
}, total=False)

FlightawareFlightStreamParams = TypedDict('FlightawareFlightStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ident': Required[str],
}, total=False)

FlightawareIfrRoutesDefaultParams = TypedDict('FlightawareIfrRoutesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'destination': Required[str],
}, total=False)

FlightawareIfrRoutesTextResponseParams = TypedDict('FlightawareIfrRoutesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'destination': Required[str],
}, total=False)

FlightawareIfrRoutesStreamParams = TypedDict('FlightawareIfrRoutesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'destination': Required[str],
}, total=False)

FlightawareLiveFlightsDefaultParams = TypedDict('FlightawareLiveFlightsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'aircraft_type': NotRequired[str],
    'airline': NotRequired[str],
    'airport': NotRequired[str],
    'include_track': NotRequired[Literal['true', 'false']],
}, total=False)

FlightawareLiveFlightsTextResponseParams = TypedDict('FlightawareLiveFlightsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'aircraft_type': NotRequired[str],
    'airline': NotRequired[str],
    'airport': NotRequired[str],
    'include_track': NotRequired[Literal['true', 'false']],
}, total=False)

FlightawareLiveFlightsStreamParams = TypedDict('FlightawareLiveFlightsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'aircraft_type': NotRequired[str],
    'airline': NotRequired[str],
    'airport': NotRequired[str],
    'include_track': NotRequired[Literal['true', 'false']],
}, total=False)

FlightawareRegistrationDefaultParams = TypedDict('FlightawareRegistrationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tail': Required[str],
}, total=False)

FlightawareRegistrationTextResponseParams = TypedDict('FlightawareRegistrationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tail': Required[str],
}, total=False)

FlightawareRegistrationStreamParams = TypedDict('FlightawareRegistrationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tail': Required[str],
}, total=False)

FlightawareSearchDefaultParams = TypedDict('FlightawareSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': Required[Literal['flight', 'airport', 'registration', 'airline', 'fir']],
    'q': Required[str],
}, total=False)

FlightawareSearchTextResponseParams = TypedDict('FlightawareSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': Required[Literal['flight', 'airport', 'registration', 'airline', 'fir']],
    'q': Required[str],
}, total=False)

FlightawareSearchStreamParams = TypedDict('FlightawareSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': Required[Literal['flight', 'airport', 'registration', 'airline', 'fir']],
    'q': Required[str],
}, total=False)

FlightawareSigmetsDefaultParams = TypedDict('FlightawareSigmetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['all', 'SIGMET', 'AIRMET']],
}, total=False)

FlightawareSigmetsTextResponseParams = TypedDict('FlightawareSigmetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['all', 'SIGMET', 'AIRMET']],
}, total=False)

FlightawareSigmetsStreamParams = TypedDict('FlightawareSigmetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['all', 'SIGMET', 'AIRMET']],
}, total=False)

FlightawareTfrsDefaultParams = TypedDict('FlightawareTfrsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FlightawareTfrsTextResponseParams = TypedDict('FlightawareTfrsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FlightawareTfrsStreamParams = TypedDict('FlightawareTfrsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FlightawareVicinityAirportsDefaultParams = TypedDict('FlightawareVicinityAirportsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'min_lon': Required[str],
    'min_lat': Required[str],
    'max_lon': Required[str],
    'max_lat': Required[str],
}, total=False)

FlightawareVicinityAirportsTextResponseParams = TypedDict('FlightawareVicinityAirportsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'min_lon': Required[str],
    'min_lat': Required[str],
    'max_lon': Required[str],
    'max_lat': Required[str],
}, total=False)

FlightawareVicinityAirportsStreamParams = TypedDict('FlightawareVicinityAirportsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'min_lon': Required[str],
    'min_lat': Required[str],
    'max_lon': Required[str],
    'max_lat': Required[str],
}, total=False)
