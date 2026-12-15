# crawlora-songkick — Songkick API client for Python

Python client for Crawlora's hosted Songkick API. It exposes 22 API endpoints covering concert discovery, artist tour dates and gigographies, venues, and festivals. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-python-homepage); the package does not run a browser or scrape
Songkick locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Songkick or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-python-pricing)

## Install

```sh
python -m pip install crawlora-songkick
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_songkick import SongkickClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SongkickClient(api_key=api_key) as client:
    result_1 = client.search(q='Radiohead', type='artists')
    print(result_1)
    result_2 = client.filters()
    print(result_2)
```

The package also exports `Client` as an alias for `SongkickClient`. Operation
methods are available directly in snake_case and through the `songkick`
group. The async package client is `AsyncSongkickClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-songkick/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-songkick/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_songkick import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='Radiohead', type='artists')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-songkick/blob/main/examples/python.py) for a complete usage example.

## Supported Songkick API endpoints

This package exposes every route below through direct snake_case methods and the `songkick` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-songkick/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
