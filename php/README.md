# Crawlora FlightAware API client for PHP (`crawlora/flightaware`)

This PHP package calls Crawlora's hosted FlightAware API at `https://api.crawlora.net/api/v1`. It exposes 20 endpoints covering flight tracking, aircraft and fleet data, airports, delays, cancellations, and aviation advisories. It does not call or scrape FlightAware directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-php-pricing)

## Install

```sh
composer require crawlora/flightaware
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Flightaware\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("flightaware-airlines", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 20 API operations.

## Supported FlightAware API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-flightaware). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/docs/usage.md).
