# Crawlora Songkick API client for Ruby (`crawlora-songkick`)

This Ruby gem calls Crawlora's hosted Songkick API at `https://api.crawlora.net/api/v1`. It exposes 22 endpoints covering concert discovery, artist tour dates and gigographies, venues, and festivals; it does not call or scrape Songkick directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-pricing)

## Install

```ruby
gem "crawlora-songkick"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/songkick"

client = Crawlora::Songkick::Client.new
result = client.request("songkick-search", JSON.parse("{\"q\": \"Radiohead\", \"type\": \"artists\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 22 API operations.

```ruby
client = Crawlora::Songkick::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Songkick API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-songkick/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-songkick) for account setup, the API operation reference, and release history.
