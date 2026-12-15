import { FlightAwareClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FlightAwareClient({ apiKey });

  const airlines = await client.airlines({  });
  console.log("airlines", airlines);
  const airport = await client.airport({ code: "KJFK" });
  console.log("airport", airport);
