"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class SongkickClient(CrawloraClient):
    """Synchronous Songkick API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-songkick-python/0.1.0')
        super().__init__(*args, **kwargs)

    def artist_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-artist-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def artist_gigography(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-artist-gigography', params, response_type=response_type, timeout=timeout, headers=headers)

    def leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def artist_media(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-artist-media', params, response_type=response_type, timeout=timeout, headers=headers)

    def artist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-artist', params, response_type=response_type, timeout=timeout, headers=headers)

    def similar_concerts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-similar-concerts', params, response_type=response_type, timeout=timeout, headers=headers)

    def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-event', params, response_type=response_type, timeout=timeout, headers=headers)

    def festivals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-festivals', params, response_type=response_type, timeout=timeout, headers=headers)

    def festival(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-festival', params, response_type=response_type, timeout=timeout, headers=headers)

    def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def genre_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-genre-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    def livestreams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-livestreams', params, response_type=response_type, timeout=timeout, headers=headers)

    def media(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-media', params, response_type=response_type, timeout=timeout, headers=headers)

    def metros(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-metros', params, response_type=response_type, timeout=timeout, headers=headers)

    def metro_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-metro-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemap(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-sitemap', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemap_file(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-sitemap-file', params, response_type=response_type, timeout=timeout, headers=headers)

    def suggestions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-suggestions', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-venue-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue_gigography(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-venue-gigography', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('songkick-venue', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncSongkickClient(AsyncCrawloraClient):
    """Asynchronous Songkick API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-songkick-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def artist_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-artist-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def artist_gigography(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-artist-gigography', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def artist_media(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-artist-media', params, response_type=response_type, timeout=timeout, headers=headers)

    async def artist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-artist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def similar_concerts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-similar-concerts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-event', params, response_type=response_type, timeout=timeout, headers=headers)

    async def festivals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-festivals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def festival(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-festival', params, response_type=response_type, timeout=timeout, headers=headers)

    async def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def genre_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-genre-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    async def livestreams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-livestreams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def media(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-media', params, response_type=response_type, timeout=timeout, headers=headers)

    async def metros(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-metros', params, response_type=response_type, timeout=timeout, headers=headers)

    async def metro_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-metro-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemap(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-sitemap', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemap_file(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-sitemap-file', params, response_type=response_type, timeout=timeout, headers=headers)

    async def suggestions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-suggestions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-venue-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue_gigography(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-venue-gigography', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('songkick-venue', params, response_type=response_type, timeout=timeout, headers=headers)
