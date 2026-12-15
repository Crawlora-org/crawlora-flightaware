# Crawlora FlightAware API client for Java

The official Java client for Crawlora's hosted FlightAware API. It exposes 20 endpoints covering flight tracking, aircraft and fleet data, airports, delays, cancellations, and aviation advisories. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-flightaware</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-java-console) to get an API key.

```java
import net.crawlora.flightaware.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.airlines(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported FlightAware API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-flightaware)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-java-api-docs)
