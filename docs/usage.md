# FlightAware API endpoint reference and client usage

This reference lists all 20 public FlightAware API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/flightaware`, `crawlora-flightaware`, and `crawlora-flightaware` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape FlightAware locally; Crawlora is independent from and not endorsed by FlightAware or its owners.

The package tracks the public API contract revision `sha256:1a8619be512b60b15d04a70f323d3d84e81c9b3e74c2b9b1501025b49a47a5c3` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `flightaware`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `aircraftFlights` | `aircraft_flights` | `flightaware.aircraft_flights` | `GET /flightaware/aircraft-flights` | `aircraft_type` (query, required), `offset` (query, optional), `order` (query, optional; values: `ident`, `aircrafttype`, `origin`, `destination`, `actualdeparturetime`, `estimatedarrivaltime`, `filed_ete`), `sort` (query, optional; values: `ASC`, `DESC`) | List airborne flights of a FlightAware aircraft type |
| `aircraftTypes` | `aircraft_types` | `flightaware.aircraft_types` | `GET /flightaware/aircraft-types` | `view` (query, optional; values: `catalog`, `airborne`) | List FlightAware aircraft types and airborne counts |
| `airlines` | `airlines` | `flightaware.airlines` | `GET /flightaware/airlines` | — | List FlightAware airlines with airborne flights |
| `airport` | `airport` | `flightaware.airport` | `GET /flightaware/airport` | `code` (query, required) | Get FlightAware live airport boards |
| `airportDirectory` | `airport_directory` | `flightaware.airport_directory` | `GET /flightaware/airport-directory` | `state` (query, required; values: `AK`, `AL`, `AR`, `AS`, `AZ`, `CA`, `CO`, `CQ`, `CT`, `DC`, `DE`, `FL`, `GA`, `GU`, `HI`, `IA`, `ID`, `IL`, `IN`, `KS`, `KY`, `LA`, `MA`, `MD`, `ME`, `MI`, `MN`, `MO`, `MQ`, `MS`, `MT`, `NC`, `ND`, `NE`, `NH`, `NJ`, `NM`, `NV`, `NY`, `OH`, `OK`, `OR`, `PA`, `PR`, `RI`, `SC`, `SD`, `TN`, `TX`, `UT`, `VA`, `VI`, `VT`, `WA`, `WI`, `WV`, `WY`) | List the airports of a US state on FlightAware |
| `airportInfo` | `airport_info` | `flightaware.airport_info` | `GET /flightaware/airport-info` | `code` (query, required), `section` (query, optional; values: `overview`, `weather`, `remarks`, `procedures`) | Get FlightAware airport information pages |
| `airportStats` | `airport_stats` | `flightaware.airport_stats` | `GET /flightaware/airport-stats` | `airport` (query, required) | Get FlightAware airport arrival and departure history |
| `cancellations` | `cancellations` | `flightaware.cancellations` | `GET /flightaware/cancellations` | `type` (query, required; values: `airline`, `origin`, `destination`, `totals`), `period` (query, optional; values: `minus3days`, `minus2days`, `yesterday`, `today`, `tomorrow`, `plus2days`), `airport` (query, optional) | Get FlightAware cancellation and delay boards |
| `delays` | `delays` | `flightaware.delays` | `GET /flightaware/delays` | `view` (query, optional; values: `map`, `list`) | Get FlightAware worldwide airport delays |
| `findflight` | `findflight` | `flightaware.findflight` | `GET /flightaware/findflight` | `origin` (query, required), `destination` (query, required) | Find FlightAware flights between two places |
| `firBoundaries` | `fir_boundaries` | `flightaware.fir_boundaries` | `GET /flightaware/fir-boundaries` | `code` (query, required) | Get a FlightAware flight information region boundary |
| `fleet` | `fleet` | `flightaware.fleet` | `GET /flightaware/fleet` | `airline` (query, required), `view` (query, optional; values: `airborne`, `cancelled`), `offset` (query, optional), `order` (query, optional; values: `ident`, `aircrafttype`, `origin`, `destination`, `actualdeparturetime`, `estimatedarrivaltime`, `filed_departuretime`), `sort` (query, optional; values: `ASC`, `DESC`) | List airborne flights of a FlightAware airline fleet |
| `flight` | `flight` | `flightaware.flight` | `GET /flightaware/flight` | `ident` (query, required) | Get a FlightAware live flight page |
| `ifrRoutes` | `ifr_routes` | `flightaware.ifr_routes` | `GET /flightaware/ifr-routes` | `origin` (query, required), `destination` (query, required) | Get FlightAware IFR routes between two airports |
| `liveFlights` | `live_flights` | `flightaware.live_flights` | `GET /flightaware/live-flights` | `aircraft_type` (query, optional), `airline` (query, optional), `airport` (query, optional), `include_track` (query, optional; values: `true`, `false`) | Get FlightAware live flight positions for a page |
| `registration` | `registration` | `flightaware.registration` | `GET /flightaware/registration` | `tail` (query, required) | Get FlightAware aircraft registration details |
| `search` | `search` | `flightaware.search` | `GET /flightaware/search` | `kind` (query, required; values: `flight`, `airport`, `registration`, `airline`, `fir`), `q` (query, required) | Search FlightAware flights, airports, registrations and airlines |
| `sigmets` | `sigmets` | `flightaware.sigmets` | `GET /flightaware/sigmets` | `type` (query, optional; values: `all`, `SIGMET`, `AIRMET`) | List FlightAware SIGMET and AIRMET weather advisories |
| `tfrs` | `tfrs` | `flightaware.tfrs` | `GET /flightaware/tfrs` | — | List FlightAware FAA temporary flight restrictions |
| `vicinityAirports` | `vicinity_airports` | `flightaware.vicinity_airports` | `GET /flightaware/vicinity-airports` | `min_lon` (query, required), `min_lat` (query, required), `max_lon` (query, required), `max_lat` (query, required) | List FlightAware airports inside a box |

## Client forms

- JavaScript: import `FlightAwareClient` (also exported as `Client`) from `@crawlora-org/flightaware`; use `new FlightAwareClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `FlightAwareClient` (also exported as `Client`) from `crawlora_flightaware`; use `with FlightAwareClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncFlightAwareClient`, used with `async with` and `await`.
- Rust: add `crawlora-flightaware` with Cargo; import `Client` and the generated operation parameter struct, then call `client.flightaware.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
