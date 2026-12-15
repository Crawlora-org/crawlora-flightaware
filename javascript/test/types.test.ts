import { FlightAwareClient } from "../src/index.js";

const client = new FlightAwareClient({ apiKey: "test-key" });
void client.aircraftFlights({"aircraft_type": "sample"});
void client.request("flightaware-aircraft-flights", {"aircraft_type": "sample"});
const streamResponse: Promise<Response> = client.request("flightaware-aircraft-flights", {"aircraft_type": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("flightaware-aircraft-flights", {"aircraft_type": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.aircraftFlights({"aircraft_type": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("flightaware-aircraft-flights", {"aircraft_type": "sample", "offset": "sample", "order": "ident", "sort": "ASC"}, { responseType: "text" });
const rawText: Promise<string> = client.request("flightaware-aircraft-flights", {"aircraft_type": "sample"}, { responseType: "text" });
void rawText;


void client.aircraftTypes();
void client.request("flightaware-aircraft-types");
// @ts-expect-error The selected operation requires its documented params.
void client.aircraftFlights();
