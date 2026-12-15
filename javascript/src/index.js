import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class FlightAwareClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-flightaware-js/0.1.0" });
    this["aircraftFlights"] = (...args) => this.request("flightaware-aircraft-flights", ...args);
    this["aircraftTypes"] = (...args) => this.request("flightaware-aircraft-types", ...args);
    this["airlines"] = (...args) => this.request("flightaware-airlines", ...args);
    this["airport"] = (...args) => this.request("flightaware-airport", ...args);
    this["airportDirectory"] = (...args) => this.request("flightaware-airport-directory", ...args);
    this["airportInfo"] = (...args) => this.request("flightaware-airport-info", ...args);
    this["airportStats"] = (...args) => this.request("flightaware-airport-stats", ...args);
    this["cancellations"] = (...args) => this.request("flightaware-cancellations", ...args);
    this["delays"] = (...args) => this.request("flightaware-delays", ...args);
    this["findflight"] = (...args) => this.request("flightaware-findflight", ...args);
    this["firBoundaries"] = (...args) => this.request("flightaware-fir-boundaries", ...args);
    this["fleet"] = (...args) => this.request("flightaware-fleet", ...args);
    this["flight"] = (...args) => this.request("flightaware-flight", ...args);
    this["ifrRoutes"] = (...args) => this.request("flightaware-ifr-routes", ...args);
    this["liveFlights"] = (...args) => this.request("flightaware-live-flights", ...args);
    this["registration"] = (...args) => this.request("flightaware-registration", ...args);
    this["search"] = (...args) => this.request("flightaware-search", ...args);
    this["sigmets"] = (...args) => this.request("flightaware-sigmets", ...args);
    this["tfrs"] = (...args) => this.request("flightaware-tfrs", ...args);
    this["vicinityAirports"] = (...args) => this.request("flightaware-vicinity-airports", ...args);
  }
}

export { FlightAwareClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default FlightAwareClient;
