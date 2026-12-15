# Crawlora FlightAware Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `20`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| flightaware | `flightaware.aircraft_flights` | `flightaware-aircraft-flights` | `GET /flightaware/aircraft-flights` | `aircraft_type` (query String required)<br>`offset` (query String)<br>`order` (query String enum{ident, aircrafttype, origin, destination, actualdeparturetime, estimatedarrivaltime, filed_ete})<br>`sort` (query String enum{ASC, DESC}) | `ApiKeyAuth` | `FlightawareAircraftFlightsResponse` |  |
| flightaware | `flightaware.aircraft_types` | `flightaware-aircraft-types` | `GET /flightaware/aircraft-types` | `view` (query String enum{catalog, airborne}) | `ApiKeyAuth` | `FlightawareAircraftTypesResponse` |  |
| flightaware | `flightaware.airlines` | `flightaware-airlines` | `GET /flightaware/airlines` | none | `ApiKeyAuth` | `FlightawareAirlinesResponse` |  |
| flightaware | `flightaware.airport` | `flightaware-airport` | `GET /flightaware/airport` | `code` (query String required) | `ApiKeyAuth` | `FlightawareAirportResponse` |  |
| flightaware | `flightaware.airport_directory` | `flightaware-airport-directory` | `GET /flightaware/airport-directory` | `state` (query String enum{AK, AL, AR, AS, AZ, CA, CO, CQ, CT, DC, DE, FL, GA, GU, HI, IA, ID, IL, IN, KS, KY, LA, MA, MD, ME, MI, MN, MO, MQ, MS, MT, NC, ND, NE, NH, NJ, NM, NV, NY, OH, OK, OR, PA, PR, RI, SC, SD, TN, TX, UT, VA, VI, VT, WA, WI, WV, WY} required) | `ApiKeyAuth` | `FlightawareAirportDirectoryResponse` |  |
| flightaware | `flightaware.airport_info` | `flightaware-airport-info` | `GET /flightaware/airport-info` | `code` (query String required)<br>`section` (query String enum{overview, weather, remarks, procedures}) | `ApiKeyAuth` | `FlightawareAirportInfoResponse` |  |
| flightaware | `flightaware.airport_stats` | `flightaware-airport-stats` | `GET /flightaware/airport-stats` | `airport` (query String required) | `ApiKeyAuth` | `FlightawareAirportStatsResponse` |  |
| flightaware | `flightaware.cancellations` | `flightaware-cancellations` | `GET /flightaware/cancellations` | `type` (query String enum{airline, origin, destination, totals} required)<br>`period` (query String enum{minus3days, minus2days, yesterday, today, tomorrow, plus2days})<br>`airport` (query String) | `ApiKeyAuth` | `FlightawareCancellationsResponse` |  |
| flightaware | `flightaware.delays` | `flightaware-delays` | `GET /flightaware/delays` | `view` (query String enum{map, list}) | `ApiKeyAuth` | `FlightawareDelaysResponse` |  |
| flightaware | `flightaware.findflight` | `flightaware-findflight` | `GET /flightaware/findflight` | `origin` (query String required)<br>`destination` (query String required) | `ApiKeyAuth` | `FlightawareFindflightResponse` |  |
| flightaware | `flightaware.fir_boundaries` | `flightaware-fir-boundaries` | `GET /flightaware/fir-boundaries` | `code` (query String required) | `ApiKeyAuth` | `FlightawareFirBoundariesResponse` |  |
| flightaware | `flightaware.fleet` | `flightaware-fleet` | `GET /flightaware/fleet` | `airline` (query String required)<br>`view` (query String enum{airborne, cancelled})<br>`offset` (query String)<br>`order` (query String enum{ident, aircrafttype, origin, destination, actualdeparturetime, estimatedarrivaltime, filed_departuretime})<br>`sort` (query String enum{ASC, DESC}) | `ApiKeyAuth` | `FlightawareFleetResponse` |  |
| flightaware | `flightaware.flight` | `flightaware-flight` | `GET /flightaware/flight` | `ident` (query String required) | `ApiKeyAuth` | `FlightawareFlightResponse` |  |
| flightaware | `flightaware.ifr_routes` | `flightaware-ifr-routes` | `GET /flightaware/ifr-routes` | `origin` (query String required)<br>`destination` (query String required) | `ApiKeyAuth` | `FlightawareIfrRoutesResponse` |  |
| flightaware | `flightaware.live_flights` | `flightaware-live-flights` | `GET /flightaware/live-flights` | `aircraft_type` (query String)<br>`airline` (query String)<br>`airport` (query String)<br>`include_track` (query String enum{true, false}) | `ApiKeyAuth` | `FlightawareLiveFlightsResponse` |  |
| flightaware | `flightaware.registration` | `flightaware-registration` | `GET /flightaware/registration` | `tail` (query String required) | `ApiKeyAuth` | `FlightawareRegistrationResponse` |  |
| flightaware | `flightaware.search` | `flightaware-search` | `GET /flightaware/search` | `kind` (query String enum{flight, airport, registration, airline, fir} required)<br>`q` (query String required) | `ApiKeyAuth` | `FlightawareSearchResponse` |  |
| flightaware | `flightaware.sigmets` | `flightaware-sigmets` | `GET /flightaware/sigmets` | `type` (query String enum{all, SIGMET, AIRMET}) | `ApiKeyAuth` | `FlightawareSigmetsResponse` |  |
| flightaware | `flightaware.tfrs` | `flightaware-tfrs` | `GET /flightaware/tfrs` | none | `ApiKeyAuth` | `FlightawareTfrsResponse` |  |
| flightaware | `flightaware.vicinity_airports` | `flightaware-vicinity-airports` | `GET /flightaware/vicinity-airports` | `min_lon` (query String required)<br>`min_lat` (query String required)<br>`max_lon` (query String required)<br>`max_lat` (query String required) | `ApiKeyAuth` | `FlightawareVicinityAirportsResponse` |  |
