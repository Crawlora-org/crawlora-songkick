# Crawlora Songkick Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `22`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| songkick | `songkick.artist_calendar` | `songkick-artist-calendar` | `GET /songkick/artists/calendar` | `artist` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `SongkickArtistCalendarResponse` |  |
| songkick | `songkick.artist_gigography` | `songkick-artist-gigography` | `GET /songkick/artists/gigography` | `artist` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `SongkickArtistGigographyResponse` |  |
| songkick | `songkick.leaderboard` | `songkick-leaderboard` | `GET /songkick/artists/leaderboard` | `board` (query String enum{trending_artists, popular_artists} required)<br>`page` (query i64) | `ApiKeyAuth` | `SongkickLeaderboardResponse` |  |
| songkick | `songkick.artist_media` | `songkick-artist-media` | `GET /songkick/artists/media` | `artist` (query String required)<br>`kind` (query String enum{photo, video} required)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `SongkickArtistMediaResponse` |  |
| songkick | `songkick.artist` | `songkick-artist` | `GET /songkick/artists/profile` | `artist` (query String required) | `ApiKeyAuth` | `SongkickArtistResponse` |  |
| songkick | `songkick.similar_concerts` | `songkick-similar-concerts` | `GET /songkick/concerts/similar-to` | `artist` (query String required) | `ApiKeyAuth` | `SongkickSimilarConcertsResponse` |  |
| songkick | `songkick.event` | `songkick-event` | `GET /songkick/events/lookup` | `kind` (query String enum{concert, festival, livestream} required)<br>`event` (query String required)<br>`festival` (query String) | `ApiKeyAuth` | `SongkickEventResponse` |  |
| songkick | `songkick.festivals` | `songkick-festivals` | `GET /songkick/festivals` | `country` (query String) | `ApiKeyAuth` | `SongkickFestivalsResponse` |  |
| songkick | `songkick.festival` | `songkick-festival` | `GET /songkick/festivals/series` | `festival` (query String required) | `ApiKeyAuth` | `SongkickFestivalResponse` |  |
| songkick | `songkick.filters` | `songkick-filters` | `GET /songkick/filters` | none | `ApiKeyAuth` | `SongkickFiltersResponse` |  |
| songkick | `songkick.genre_guide` | `songkick-genre-guide` | `GET /songkick/genres/guide` | `genre` (query String enum{rock, hip-hop, pop, metal, electronic, country, comedy} required) | `ApiKeyAuth` | `SongkickGenreGuideResponse` |  |
| songkick | `songkick.livestreams` | `songkick-livestreams` | `GET /songkick/livestreams` | none | `ApiKeyAuth` | `SongkickLivestreamsResponse` |  |
| songkick | `songkick.media` | `songkick-media` | `GET /songkick/media/lookup` | `kind` (query String enum{photo, video} required)<br>`id` (query String required) | `ApiKeyAuth` | `SongkickMediaResponse` |  |
| songkick | `songkick.metros` | `songkick-metros` | `GET /songkick/metros` | none | `ApiKeyAuth` | `SongkickMetrosResponse` |  |
| songkick | `songkick.metro_calendar` | `songkick-metro-calendar` | `GET /songkick/metros/calendar` | `metro` (query String required)<br>`genre` (query String enum{rock, comedy, pop, hip-hop, r-and-b, indie-alternative, electronic, country, classical, metal, latin, folk, jazz, funk-soul, reggae})<br>`period` (query String)<br>`min_date` (query String)<br>`max_date` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `SongkickMetroCalendarResponse` |  |
| songkick | `songkick.search` | `songkick-search` | `GET /songkick/search` | `q` (query String required)<br>`type` (query String enum{events, past_events, artists, venues, cities})<br>`page` (query i64) | `ApiKeyAuth` | `SongkickSearchResponse` |  |
| songkick | `songkick.sitemap` | `songkick-sitemap` | `GET /songkick/sitemaps` | none | `ApiKeyAuth` | `SongkickSitemapResponse` |  |
| songkick | `songkick.sitemap_file` | `songkick-sitemap-file` | `GET /songkick/sitemaps/file` | `path` (query String required) | `ApiKeyAuth` | `SongkickSitemapFileResponse` |  |
| songkick | `songkick.suggestions` | `songkick-suggestions` | `GET /songkick/suggestions` | `q` (query String required) | `ApiKeyAuth` | `SongkickSuggestionsResponse` |  |
| songkick | `songkick.venue_calendar` | `songkick-venue-calendar` | `GET /songkick/venues/calendar` | `venue` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `SongkickVenueCalendarResponse` |  |
| songkick | `songkick.venue_gigography` | `songkick-venue-gigography` | `GET /songkick/venues/gigography` | `venue` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `SongkickVenueGigographyResponse` |  |
| songkick | `songkick.venue` | `songkick-venue` | `GET /songkick/venues/profile` | `venue` (query String required) | `ApiKeyAuth` | `SongkickVenueResponse` |  |
