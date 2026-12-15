use crawlora_songkick::{serde_json, Client, SongkickSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .songkick
        .search(SongkickSearchParams {
            q: Some("Radiohead".to_owned()),
            type_: Some("artists".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: serde_json::Value = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
