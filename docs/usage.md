# Songkick API endpoint reference and client usage

This reference lists all 22 public Songkick API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/songkick`, `crawlora-songkick`, and `crawlora-songkick` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Songkick locally; Crawlora is independent from and not endorsed by Songkick or its owners.

The package tracks the public API contract revision `sha256:db1eb56c97c01d1229350b6069baa33e51c223a4480338c74147a7016547221c` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `songkick`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `artist` | `artist` | `songkick.artist` | `GET /songkick/artists/profile` | `artist` (query, required) | Get a Songkick artist profile |
| `artistCalendar` | `artist_calendar` | `songkick.artist_calendar` | `GET /songkick/artists/calendar` | `artist` (query, required), `page` (query, optional) | Get a Songkick artist’s upcoming shows |
| `artistGigography` | `artist_gigography` | `songkick.artist_gigography` | `GET /songkick/artists/gigography` | `artist` (query, required), `page` (query, optional) | List a Songkick artist’s past concerts |
| `artistMedia` | `artist_media` | `songkick.artist_media` | `GET /songkick/artists/media` | `artist` (query, required), `kind` (query, required; values: `photo`, `video`), `page` (query, optional), `per_page` (query, optional) | List photos or videos for a Songkick artist |
| `event` | `event` | `songkick.event` | `GET /songkick/events/lookup` | `kind` (query, required; values: `concert`, `festival`, `livestream`), `event` (query, required), `festival` (query, optional) | Get a Songkick event |
| `festival` | `festival` | `songkick.festival` | `GET /songkick/festivals/series` | `festival` (query, required) | List events in a Songkick festival series |
| `festivals` | `festivals` | `songkick.festivals` | `GET /songkick/festivals` | `country` (query, optional) | List Songkick festivals and country filters |
| `filters` | `filters` | `songkick.filters` | `GET /songkick/filters` | — | List Songkick parameter values |
| `genreGuide` | `genre_guide` | `songkick.genre_guide` | `GET /songkick/genres/guide` | `genre` (query, required; values: `rock`, `hip-hop`, `pop`, `metal`, `electronic`, `country`, `comedy`) | Get a Songkick global genre guide |
| `leaderboard` | `leaderboard` | `songkick.leaderboard` | `GET /songkick/artists/leaderboard` | `board` (query, required; values: `trending_artists`, `popular_artists`), `page` (query, optional) | Get a Songkick artist leaderboard |
| `livestreams` | `livestreams` | `songkick.livestreams` | `GET /songkick/livestreams` | — | List upcoming Songkick livestream concerts |
| `media` | `media` | `songkick.media` | `GET /songkick/media/lookup` | `kind` (query, required; values: `photo`, `video`), `id` (query, required) | Get a Songkick photo or video |
| `metroCalendar` | `metro_calendar` | `songkick.metro_calendar` | `GET /songkick/metros/calendar` | `metro` (query, required), `genre` (query, optional; values: `rock`, `comedy`, `pop`, `hip-hop`, `r-and-b`, `indie-alternative`, `electronic`, `country`, `classical`, `metal`, `latin`, `folk`, `jazz`, `funk-soul`, `reggae`), `period` (query, optional), `min_date` (query, optional), `max_date` (query, optional), `page` (query, optional) | Get a Songkick metro calendar |
| `metros` | `metros` | `songkick.metros` | `GET /songkick/metros` | — | List Songkick metro areas and published periods |
| `search` | `search` | `songkick.search` | `GET /songkick/search` | `q` (query, required), `type` (query, optional; values: `events`, `past_events`, `artists`, `venues`, `cities`), `page` (query, optional) | Search Songkick events and directories |
| `similarConcerts` | `similar_concerts` | `songkick.similar_concerts` | `GET /songkick/concerts/similar-to` | `artist` (query, required) | Browse a Songkick similar-concert page |
| `sitemap` | `sitemap` | `songkick.sitemap` | `GET /songkick/sitemaps` | — | List Songkick’s published sitemap files |
| `sitemapFile` | `sitemap_file` | `songkick.sitemap_file` | `GET /songkick/sitemaps/file` | `path` (query, required) | Read resource links in a Songkick sitemap file |
| `suggestions` | `suggestions` | `songkick.suggestions` | `GET /songkick/suggestions` | `q` (query, required) | Get Songkick search suggestions |
| `venue` | `venue` | `songkick.venue` | `GET /songkick/venues/profile` | `venue` (query, required) | Get a Songkick venue and calendar |
| `venueCalendar` | `venue_calendar` | `songkick.venue_calendar` | `GET /songkick/venues/calendar` | `venue` (query, required), `page` (query, optional) | List upcoming concerts at a Songkick venue |
| `venueGigography` | `venue_gigography` | `songkick.venue_gigography` | `GET /songkick/venues/gigography` | `venue` (query, required), `page` (query, optional) | List past concerts at a Songkick venue |

## Client forms

- JavaScript: import `SongkickClient` (also exported as `Client`) from `@crawlora-org/songkick`; use `new SongkickClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SongkickClient` (also exported as `Client`) from `crawlora_songkick`; use `with SongkickClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSongkickClient`, used with `async with` and `await`.
- Rust: add `crawlora-songkick` with Cargo; import `Client` and the generated operation parameter struct, then call `client.songkick.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-songkick/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
