# Crawlora FlightAware API client for Ruby (`crawlora-flightaware`)

This Ruby gem calls Crawlora's hosted FlightAware API at `https://api.crawlora.net/api/v1`. It exposes 20 endpoints covering flight tracking, aircraft and fleet data, airports, delays, cancellations, and aviation advisories; it does not call or scrape FlightAware directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-ruby-pricing)

## Install

```ruby
gem "crawlora-flightaware"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/flightaware"

client = Crawlora::Flightaware::Client.new
result = client.request("flightaware-airlines", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 20 API operations.

```ruby
client = Crawlora::Flightaware::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported FlightAware API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-flightaware) for account setup, the API operation reference, and release history.
