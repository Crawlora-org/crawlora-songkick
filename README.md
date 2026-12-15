# Songkick clients for Crawlora

Official Crawlora client packages for the hosted Songkick API. Access 22 API endpoints covering concert discovery, artist tour dates and gigographies, venues, and festivals from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Songkick locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Songkick or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/songkick`](javascript/README.md)
- Python: [`crawlora-songkick`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-songkick`](go.mod)
- Ruby: [`crawlora-songkick`](ruby/README.md)
- Java: [`net.crawlora:crawlora-songkick:0.1.0`](java/README.md)
- PHP: [`crawlora/songkick`](php/README.md)
- Rust: [`crawlora-songkick`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 22 selected public Songkick API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/songkick/artists/calendar` | `songkick-artist-calendar` | Get a Songkick artist’s upcoming shows |
| `GET` | `/songkick/artists/gigography` | `songkick-artist-gigography` | List a Songkick artist’s past concerts |
| `GET` | `/songkick/artists/leaderboard` | `songkick-leaderboard` | Get a Songkick artist leaderboard |
| `GET` | `/songkick/artists/media` | `songkick-artist-media` | List photos or videos for a Songkick artist |
| `GET` | `/songkick/artists/profile` | `songkick-artist` | Get a Songkick artist profile |
| `GET` | `/songkick/concerts/similar-to` | `songkick-similar-concerts` | Browse a Songkick similar-concert page |
| `GET` | `/songkick/events/lookup` | `songkick-event` | Get a Songkick event |
| `GET` | `/songkick/festivals` | `songkick-festivals` | List Songkick festivals and country filters |
| `GET` | `/songkick/festivals/series` | `songkick-festival` | List events in a Songkick festival series |
| `GET` | `/songkick/filters` | `songkick-filters` | List Songkick parameter values |
| `GET` | `/songkick/genres/guide` | `songkick-genre-guide` | Get a Songkick global genre guide |
| `GET` | `/songkick/livestreams` | `songkick-livestreams` | List upcoming Songkick livestream concerts |
| `GET` | `/songkick/media/lookup` | `songkick-media` | Get a Songkick photo or video |
| `GET` | `/songkick/metros` | `songkick-metros` | List Songkick metro areas and published periods |
| `GET` | `/songkick/metros/calendar` | `songkick-metro-calendar` | Get a Songkick metro calendar |
| `GET` | `/songkick/search` | `songkick-search` | Search Songkick events and directories |
| `GET` | `/songkick/sitemaps` | `songkick-sitemap` | List Songkick’s published sitemap files |
| `GET` | `/songkick/sitemaps/file` | `songkick-sitemap-file` | Read resource links in a Songkick sitemap file |
| `GET` | `/songkick/suggestions` | `songkick-suggestions` | Get Songkick search suggestions |
| `GET` | `/songkick/venues/calendar` | `songkick-venue-calendar` | List upcoming concerts at a Songkick venue |
| `GET` | `/songkick/venues/gigography` | `songkick-venue-gigography` | List past concerts at a Songkick venue |
| `GET` | `/songkick/venues/profile` | `songkick-venue` | Get a Songkick venue and calendar |

## License

MIT. See [LICENSE](LICENSE).
