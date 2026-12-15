use crawlora_flightaware::{
    Client, FlightawareAirlinesParams, ModelFlightawareFlightAwareResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.flightaware.airlines(Default::default()).await?;
    let data: ModelFlightawareFlightAwareResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
