# crawlora-flightaware — FlightAware API client for Python

Python client for Crawlora's hosted FlightAware API. It exposes 20 API endpoints covering flight tracking, aircraft and fleet data, airports, delays, cancellations, and aviation advisories. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-python-homepage); the package does not run a browser or scrape
FlightAware locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
FlightAware or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-python-pricing)

## Install

```sh
python -m pip install crawlora-flightaware
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightaware-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_flightaware import FlightAwareClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FlightAwareClient(api_key=api_key) as client:
    result_1 = client.airlines()
    print(result_1)
    result_2 = client.airport(code='KJFK')
    print(result_2)
```

The package also exports `Client` as an alias for `FlightAwareClient`. Operation
methods are available directly in snake_case and through the `flightaware`
group. The async package client is `AsyncFlightAwareClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_flightaware import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.airlines()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/examples/python.py) for a complete usage example.

## Supported FlightAware API endpoints

This package exposes every route below through direct snake_case methods and the `flightaware` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-flightaware/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
