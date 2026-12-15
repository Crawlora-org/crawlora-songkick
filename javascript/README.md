# @crawlora-org/songkick — Songkick API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Songkick API.
It exposes 22 API endpoints for concert discovery, artist tour dates and gigographies, venues, and festivals through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-javascript-homepage). It does not run a browser or scrape Songkick locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Songkick or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-javascript-pricing)

## Install

```sh
npm install @crawlora-org/songkick
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SongkickClient } from "@crawlora-org/songkick";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SongkickClient({ apiKey });
const result1 = await client.search({ q: "Radiohead", type: "artists" });
console.log(result1);
const result2 = await client.filters({});
console.log(result2);
```

The client also exports `Client` as an alias for `SongkickClient`. Operation
methods are available directly in camelCase and through the `songkick`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-songkick/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-songkick/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Songkick API endpoints

This package exposes each route below as a direct method and through the `songkick` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-songkick/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
