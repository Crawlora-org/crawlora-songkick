# Crawlora Songkick JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `22`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| songkick | `songkick.artistCalendar` | `songkick-artist-calendar` | `GET /songkick/artists/calendar` | `artist` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `SongkickArtistCalendarResponse` |  |
| songkick | `songkick.artistGigography` | `songkick-artist-gigography` | `GET /songkick/artists/gigography` | `artist` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `SongkickArtistGigographyResponse` |  |
| songkick | `songkick.leaderboard` | `songkick-leaderboard` | `GET /songkick/artists/leaderboard` | `board` (query "trending_artists" \| "popular_artists" required)<br>`page` (query number) | `ApiKeyAuth` | `SongkickLeaderboardResponse` |  |
| songkick | `songkick.artistMedia` | `songkick-artist-media` | `GET /songkick/artists/media` | `artist` (query string required)<br>`kind` (query "photo" \| "video" required)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `SongkickArtistMediaResponse` |  |
| songkick | `songkick.artist` | `songkick-artist` | `GET /songkick/artists/profile` | `artist` (query string required) | `ApiKeyAuth` | `SongkickArtistResponse` |  |
| songkick | `songkick.similarConcerts` | `songkick-similar-concerts` | `GET /songkick/concerts/similar-to` | `artist` (query string required) | `ApiKeyAuth` | `SongkickSimilarConcertsResponse` |  |
| songkick | `songkick.event` | `songkick-event` | `GET /songkick/events/lookup` | `kind` (query "concert" \| "festival" \| "livestream" required)<br>`event` (query string required)<br>`festival` (query string) | `ApiKeyAuth` | `SongkickEventResponse` |  |
| songkick | `songkick.festivals` | `songkick-festivals` | `GET /songkick/festivals` | `country` (query string) | `ApiKeyAuth` | `SongkickFestivalsResponse` |  |
| songkick | `songkick.festival` | `songkick-festival` | `GET /songkick/festivals/series` | `festival` (query string required) | `ApiKeyAuth` | `SongkickFestivalResponse` |  |
| songkick | `songkick.filters` | `songkick-filters` | `GET /songkick/filters` | none | `ApiKeyAuth` | `SongkickFiltersResponse` |  |
| songkick | `songkick.genreGuide` | `songkick-genre-guide` | `GET /songkick/genres/guide` | `genre` (query "rock" \| "hip-hop" \| "pop" \| "metal" \| "electronic" \| "country" \| "comedy" required) | `ApiKeyAuth` | `SongkickGenreGuideResponse` |  |
| songkick | `songkick.livestreams` | `songkick-livestreams` | `GET /songkick/livestreams` | none | `ApiKeyAuth` | `SongkickLivestreamsResponse` |  |
| songkick | `songkick.media` | `songkick-media` | `GET /songkick/media/lookup` | `kind` (query "photo" \| "video" required)<br>`id` (query string required) | `ApiKeyAuth` | `SongkickMediaResponse` |  |
| songkick | `songkick.metros` | `songkick-metros` | `GET /songkick/metros` | none | `ApiKeyAuth` | `SongkickMetrosResponse` |  |
| songkick | `songkick.metroCalendar` | `songkick-metro-calendar` | `GET /songkick/metros/calendar` | `metro` (query string required)<br>`genre` (query "rock" \| "comedy" \| "pop" \| "hip-hop" \| "r-and-b" \| "indie-alternative" \| "electronic" \| "country" \| "classical" \| "metal" \| "latin" \| "folk" \| "jazz" \| "funk-soul" \| "reggae")<br>`period` (query string)<br>`min_date` (query string)<br>`max_date` (query string)<br>`page` (query number) | `ApiKeyAuth` | `SongkickMetroCalendarResponse` |  |
| songkick | `songkick.search` | `songkick-search` | `GET /songkick/search` | `q` (query string required)<br>`type` (query "events" \| "past_events" \| "artists" \| "venues" \| "cities")<br>`page` (query number) | `ApiKeyAuth` | `SongkickSearchResponse` |  |
| songkick | `songkick.sitemap` | `songkick-sitemap` | `GET /songkick/sitemaps` | none | `ApiKeyAuth` | `SongkickSitemapResponse` |  |
| songkick | `songkick.sitemapFile` | `songkick-sitemap-file` | `GET /songkick/sitemaps/file` | `path` (query string required) | `ApiKeyAuth` | `SongkickSitemapFileResponse` |  |
| songkick | `songkick.suggestions` | `songkick-suggestions` | `GET /songkick/suggestions` | `q` (query string required) | `ApiKeyAuth` | `SongkickSuggestionsResponse` |  |
| songkick | `songkick.venueCalendar` | `songkick-venue-calendar` | `GET /songkick/venues/calendar` | `venue` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `SongkickVenueCalendarResponse` |  |
| songkick | `songkick.venueGigography` | `songkick-venue-gigography` | `GET /songkick/venues/gigography` | `venue` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `SongkickVenueGigographyResponse` |  |
| songkick | `songkick.venue` | `songkick-venue` | `GET /songkick/venues/profile` | `venue` (query string required) | `ApiKeyAuth` | `SongkickVenueResponse` |  |
