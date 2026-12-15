# Crawlora Songkick API client for Java

The official Java client for Crawlora's hosted Songkick API. It exposes 22 endpoints covering concert discovery, artist tour dates and gigographies, venues, and festivals. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-songkick</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-java-console) to get an API key.

```java
import net.crawlora.songkick.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "Radiohead"), Map.entry("type", "artists")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Songkick API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-songkick/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-songkick)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-java-api-docs)
