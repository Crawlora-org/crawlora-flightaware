import os

from crawlora_flightaware import FlightAwareClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FlightAwareClient(api_key=api_key) as client:
    airlines = client.airlines()
    print('airlines', airlines)
    airport = client.airport(code='KJFK')
    print('airport', airport)
