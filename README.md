# FlightAware clients for Crawlora

Official Crawlora client packages for the hosted FlightAware API. Access 20 API endpoints covering flight tracking, aircraft and fleet data, airports, delays, cancellations, and aviation advisories from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape FlightAware locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by FlightAware or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/flightaware`](javascript/README.md)
- Python: [`crawlora-flightaware`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-flightaware`](go.mod)
- Ruby: [`crawlora-flightaware`](ruby/README.md)
- Java: [`net.crawlora:crawlora-flightaware:0.1.0`](java/README.md)
- PHP: [`crawlora/flightaware`](php/README.md)
- Rust: [`crawlora-flightaware`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 20 selected public FlightAware API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/flightaware/aircraft-flights` | `flightaware-aircraft-flights` | List airborne flights of a FlightAware aircraft type |
| `GET` | `/flightaware/aircraft-types` | `flightaware-aircraft-types` | List FlightAware aircraft types and airborne counts |
| `GET` | `/flightaware/airlines` | `flightaware-airlines` | List FlightAware airlines with airborne flights |
| `GET` | `/flightaware/airport` | `flightaware-airport` | Get FlightAware live airport boards |
| `GET` | `/flightaware/airport-directory` | `flightaware-airport-directory` | List the airports of a US state on FlightAware |
| `GET` | `/flightaware/airport-info` | `flightaware-airport-info` | Get FlightAware airport information pages |
| `GET` | `/flightaware/airport-stats` | `flightaware-airport-stats` | Get FlightAware airport arrival and departure history |
| `GET` | `/flightaware/cancellations` | `flightaware-cancellations` | Get FlightAware cancellation and delay boards |
| `GET` | `/flightaware/delays` | `flightaware-delays` | Get FlightAware worldwide airport delays |
| `GET` | `/flightaware/findflight` | `flightaware-findflight` | Find FlightAware flights between two places |
| `GET` | `/flightaware/fir-boundaries` | `flightaware-fir-boundaries` | Get a FlightAware flight information region boundary |
| `GET` | `/flightaware/fleet` | `flightaware-fleet` | List airborne flights of a FlightAware airline fleet |
| `GET` | `/flightaware/flight` | `flightaware-flight` | Get a FlightAware live flight page |
| `GET` | `/flightaware/ifr-routes` | `flightaware-ifr-routes` | Get FlightAware IFR routes between two airports |
| `GET` | `/flightaware/live-flights` | `flightaware-live-flights` | Get FlightAware live flight positions for a page |
| `GET` | `/flightaware/registration` | `flightaware-registration` | Get FlightAware aircraft registration details |
| `GET` | `/flightaware/search` | `flightaware-search` | Search FlightAware flights, airports, registrations and airlines |
| `GET` | `/flightaware/sigmets` | `flightaware-sigmets` | List FlightAware SIGMET and AIRMET weather advisories |
| `GET` | `/flightaware/tfrs` | `flightaware-tfrs` | List FlightAware FAA temporary flight restrictions |
| `GET` | `/flightaware/vicinity-airports` | `flightaware-vicinity-airports` | List FlightAware airports inside a box |

## License

MIT. See [LICENSE](LICENSE).
