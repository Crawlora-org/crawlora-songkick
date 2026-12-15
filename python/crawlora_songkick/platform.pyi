from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSongkickVenueProfile = TypedDict('ModelSongkickVenueProfile', {
    'description': NotRequired[str],
    'events': NotRequired[list[dict[str, Any]]],
    'facts': NotRequired[list[ModelSongkickVenueFact]],
    'location': NotRequired[str],
    'metro_url': NotRequired[str],
    'next_page': NotRequired[int],
    'past_concert_count': NotRequired[int],
    'photos': NotRequired[ModelSongkickMediaPreview],
    'resource': NotRequired[dict[str, Any]],
    'upcoming_concert_count': NotRequired[int],
}, total=False)

ModelSongkickMediaPreview = TypedDict('ModelSongkickMediaPreview', {
    'featured_embed_url': NotRequired[str],
    'items': NotRequired[list[ModelSongkickMediaItem]],
    'published_count': NotRequired[int],
}, total=False)

ModelSongkickMediaItem = TypedDict('ModelSongkickMediaItem', {
    'embed_url': NotRequired[str],
    'id': NotRequired[str],
    'thumbnail': NotRequired[ModelSongkickMediaImage],
    'url': NotRequired[str],
}, total=False)

ModelSongkickMediaImage = TypedDict('ModelSongkickMediaImage', {
    'alt': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickVenueFact = TypedDict('ModelSongkickVenueFact', {
    'label': NotRequired[str],
    'url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelSongkickCalendar = TypedDict('ModelSongkickCalendar', {
    'events': NotRequired[list[dict[str, Any]]],
    'next_page': NotRequired[int],
    'resource': NotRequired[dict[str, Any]],
}, total=False)

ModelSongkickSourceObject = dict[str, Any]

ModelSongkickSitemapEntry = TypedDict('ModelSongkickSitemapEntry', {
    'last_modified': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickSearchPage = TypedDict('ModelSongkickSearchPage', {
    'next_page': NotRequired[int],
    'page': NotRequired[int],
    'q': NotRequired[str],
    'results': NotRequired[list[ModelSongkickSearchHit]],
    'type': NotRequired[str],
}, total=False)

ModelSongkickSearchHit = TypedDict('ModelSongkickSearchHit', {
    'id': NotRequired[str],
    'kind': NotRequired[str],
    'name': NotRequired[str],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickMetroCalendarPage = TypedDict('ModelSongkickMetroCalendarPage', {
    'events': NotRequired[list[dict[str, Any]]],
    'genres': NotRequired[list[str]],
    'next_page': NotRequired[int],
    'periods': NotRequired[list[str]],
    'popular_tickets': NotRequired[list[ModelSongkickMetroTicketCard]],
    'resource': NotRequired[dict[str, Any]],
    'upcoming_count': NotRequired[int],
}, total=False)

ModelSongkickMetroTicketCard = TypedDict('ModelSongkickMetroTicketCard', {
    'artist': NotRequired[str],
    'artist_id': NotRequired[str],
    'artist_url': NotRequired[str],
    'date': NotRequired[str],
    'event_id': NotRequired[str],
    'event_url': NotRequired[str],
    'image': NotRequired[ModelSongkickMediaImage],
    'location': NotRequired[str],
    'venue': NotRequired[str],
}, total=False)

ModelSongkickMetroEntry = TypedDict('ModelSongkickMetroEntry', {
    'genres': NotRequired[list[str]],
    'id': NotRequired[str],
    'periods': NotRequired[list[str]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickMediaDetail = TypedDict('ModelSongkickMediaDetail', {
    'artist_url': NotRequired[str],
    'attribution': NotRequired[str],
    'caption': NotRequired[str],
    'embed_url': NotRequired[str],
    'id': NotRequired[str],
    'image': NotRequired[ModelSongkickMediaImage],
    'kind': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickGenreGuidePage = TypedDict('ModelSongkickGenreGuidePage', {
    'genre': NotRequired[str],
    'introduction': NotRequired[list[str]],
    'nearby_concerts': NotRequired[ModelSongkickGenreGuideSection],
    'title': NotRequired[str],
    'top_cities': NotRequired[ModelSongkickGenreGuideSection],
    'top_rated_artists': NotRequired[ModelSongkickGenreGuideSection],
    'top_venues': NotRequired[ModelSongkickGenreGuideSection],
    'trending_artists': NotRequired[ModelSongkickGenreArtistCharts],
    'url': NotRequired[str],
}, total=False)

ModelSongkickGenreArtistCharts = TypedDict('ModelSongkickGenreArtistCharts', {
    'charts': NotRequired[list[ModelSongkickGenreGuideSection]],
    'heading': NotRequired[str],
    'paragraphs': NotRequired[list[str]],
}, total=False)

ModelSongkickGenreGuideSection = TypedDict('ModelSongkickGenreGuideSection', {
    'cards': NotRequired[list[ModelSongkickGenreGuideCard]],
    'heading': NotRequired[str],
    'paragraphs': NotRequired[list[str]],
}, total=False)

ModelSongkickGenreGuideCard = TypedDict('ModelSongkickGenreGuideCard', {
    'image': NotRequired[ModelSongkickMediaImage],
    'name': NotRequired[str],
    'rank': NotRequired[str],
    'review': NotRequired[ModelSongkickArtistReview],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickArtistReview = TypedDict('ModelSongkickArtistReview', {
    'author': NotRequired[str],
    'avatar': NotRequired[ModelSongkickMediaImage],
    'id': NotRequired[str],
    'paragraphs': NotRequired[list[str]],
}, total=False)

ModelSongkickFilterValues = TypedDict('ModelSongkickFilterValues', {
    'event_kinds': NotRequired[list[str]],
    'genre_guides': NotRequired[list[str]],
    'genres': NotRequired[list[str]],
    'leaderboards': NotRequired[list[str]],
    'media_kinds': NotRequired[list[str]],
    'search_types': NotRequired[list[str]],
}, total=False)

ModelSongkickFestivalPage = TypedDict('ModelSongkickFestivalPage', {
    'events': NotRequired[list[dict[str, Any]]],
    'next_page': NotRequired[int],
    'past': NotRequired[ModelSongkickFestivalOccurrenceGroup],
    'popular_festivals': NotRequired[ModelSongkickFestivalHighlights],
    'resource': NotRequired[dict[str, Any]],
    'upcoming': NotRequired[ModelSongkickFestivalOccurrenceGroup],
}, total=False)

ModelSongkickFestivalOccurrenceGroup = TypedDict('ModelSongkickFestivalOccurrenceGroup', {
    'heading': NotRequired[str],
    'occurrences': NotRequired[list[ModelSongkickFestivalOccurrence]],
}, total=False)

ModelSongkickFestivalOccurrence = TypedDict('ModelSongkickFestivalOccurrence', {
    'date_time': NotRequired[str],
    'primary_detail': NotRequired[str],
    'secondary_detail': NotRequired[str],
    'tertiary_detail': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickFestivalHighlights = TypedDict('ModelSongkickFestivalHighlights', {
    'cards': NotRequired[list[ModelSongkickFestivalHighlightCard]],
    'heading': NotRequired[str],
}, total=False)

ModelSongkickFestivalHighlightCard = TypedDict('ModelSongkickFestivalHighlightCard', {
    'artists': NotRequired[list[ModelSongkickFestivalArtistLink]],
    'date_label': NotRequired[str],
    'event': NotRequired[str],
    'festival': NotRequired[str],
    'image': NotRequired[ModelSongkickMediaImage],
    'location': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickFestivalArtistLink = TypedDict('ModelSongkickFestivalArtistLink', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickFestivalDirectory = TypedDict('ModelSongkickFestivalDirectory', {
    'countries': NotRequired[list[ModelSongkickCountry]],
    'events': NotRequired[list[dict[str, Any]]],
    'next_page': NotRequired[int],
    'popular_festivals': NotRequired[ModelSongkickFestivalHighlights],
    'resource': NotRequired[dict[str, Any]],
}, total=False)

ModelSongkickCountry = TypedDict('ModelSongkickCountry', {
    'label': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickSimilarConcertsPage = TypedDict('ModelSongkickSimilarConcertsPage', {
    'artist': NotRequired[ModelSongkickSimilarConcertArtist],
    'heading': NotRequired[str],
    'sections': NotRequired[list[ModelSongkickSimilarConcertSection]],
    'similar_artists': NotRequired[list[ModelSongkickSimilarConcertArtist]],
    'url': NotRequired[str],
}, total=False)

ModelSongkickSimilarConcertArtist = TypedDict('ModelSongkickSimilarConcertArtist', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSongkickSimilarConcertSection = TypedDict('ModelSongkickSimilarConcertSection', {
    'concerts': NotRequired[list[ModelSongkickEventRecommendation]],
    'description': NotRequired[str],
    'heading': NotRequired[str],
    'kind': NotRequired[str],
}, total=False)

ModelSongkickEventRecommendation = TypedDict('ModelSongkickEventRecommendation', {
    'artist': NotRequired[str],
    'date': NotRequired[str],
    'id': NotRequired[str],
    'image': NotRequired[ModelSongkickMediaImage],
    'kind': NotRequired[str],
    'location': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[str],
}, total=False)

ModelSongkickArtistProfile = TypedDict('ModelSongkickArtistProfile', {
    'biography': NotRequired[ModelSongkickArtistBiography],
    'events': NotRequired[list[dict[str, Any]]],
    'fans_tracking': NotRequired[int],
    'live_reviews': NotRequired[list[ModelSongkickArtistReview]],
    'more_events_url': NotRequired[str],
    'next_page': NotRequired[int],
    'past_event_count': NotRequired[int],
    'photos': NotRequired[ModelSongkickMediaPreview],
    'related_artists': NotRequired[list[ModelSongkickArtistRecommendation]],
    'related_events': NotRequired[list[ModelSongkickEventRecommendation]],
    'resource': NotRequired[dict[str, Any]],
    'stats': NotRequired[ModelSongkickArtistStats],
    'status': NotRequired[str],
    'upcoming_event_count': NotRequired[int],
    'verified': NotRequired[bool],
    'videos': NotRequired[ModelSongkickMediaPreview],
}, total=False)

ModelSongkickArtistStats = TypedDict('ModelSongkickArtistStats', {
    'cards': NotRequired[list[ModelSongkickArtistStatCard]],
}, total=False)

ModelSongkickArtistStatCard = TypedDict('ModelSongkickArtistStatCard', {
    'kind': NotRequired[str],
    'rows': NotRequired[list[ModelSongkickArtistStatRow]],
    'title': NotRequired[str],
}, total=False)

ModelSongkickArtistStatRow = TypedDict('ModelSongkickArtistStatRow', {
    'count': NotRequired[int],
    'current': NotRequired[bool],
    'image': NotRequired[ModelSongkickMediaImage],
    'label': NotRequired[str],
    'rank': NotRequired[int],
    'url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelSongkickArtistRecommendation = TypedDict('ModelSongkickArtistRecommendation', {
    'id': NotRequired[str],
    'image': NotRequired[ModelSongkickMediaImage],
    'name': NotRequired[str],
}, total=False)

ModelSongkickArtistBiography = TypedDict('ModelSongkickArtistBiography', {
    'paragraphs': NotRequired[list[str]],
    'standfirst': NotRequired[str],
}, total=False)

ModelSongkickMediaPage = TypedDict('ModelSongkickMediaPage', {
    'items': NotRequired[list[ModelSongkickMediaItem]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

ModelSongkickLeaderboardPage = TypedDict('ModelSongkickLeaderboardPage', {
    'columns': NotRequired[list[str]],
    'next_page': NotRequired[int],
    'rows': NotRequired[list[ModelSongkickLeaderboardRow]],
}, total=False)

ModelSongkickLeaderboardRow = TypedDict('ModelSongkickLeaderboardRow', {
    'artist': NotRequired[str],
    'cells': NotRequired[list[str]],
    'rank': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelSongkickArtistCalendarPage = TypedDict('ModelSongkickArtistCalendarPage', {
    'events': NotRequired[list[dict[str, Any]]],
    'next_page': NotRequired[int],
    'past_events_preview': NotRequired[list[dict[str, Any]]],
    'resource': NotRequired[dict[str, Any]],
}, total=False)

SongkickArtistCalendarResponse = Any
SongkickArtistCalendarParams = TypedDict('SongkickArtistCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'artist': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickArtistGigographyResponse = Any
SongkickArtistGigographyParams = TypedDict('SongkickArtistGigographyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'artist': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickLeaderboardResponse = Any
SongkickLeaderboardParams = TypedDict('SongkickLeaderboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'board': Required[Literal['trending_artists', 'popular_artists']],
    'page': NotRequired[int],
}, total=False)

SongkickArtistMediaResponse = Any
SongkickArtistMediaParams = TypedDict('SongkickArtistMediaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'artist': Required[str],
    'kind': Required[Literal['photo', 'video']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SongkickArtistResponse = Any
SongkickArtistParams = TypedDict('SongkickArtistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'artist': Required[str],
}, total=False)

SongkickSimilarConcertsResponse = Any
SongkickSimilarConcertsParams = TypedDict('SongkickSimilarConcertsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'artist': Required[str],
}, total=False)

SongkickEventResponse = Any
SongkickEventParams = TypedDict('SongkickEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': Required[Literal['concert', 'festival', 'livestream']],
    'event': Required[str],
    'festival': NotRequired[str],
}, total=False)

SongkickFestivalsResponse = Any
SongkickFestivalsParams = TypedDict('SongkickFestivalsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
}, total=False)

SongkickFestivalResponse = Any
SongkickFestivalParams = TypedDict('SongkickFestivalParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'festival': Required[str],
}, total=False)

SongkickFiltersResponse = Any
SongkickFiltersParams = TypedDict('SongkickFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SongkickGenreGuideResponse = Any
SongkickGenreGuideParams = TypedDict('SongkickGenreGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'genre': Required[Literal['rock', 'hip-hop', 'pop', 'metal', 'electronic', 'country', 'comedy']],
}, total=False)

SongkickLivestreamsResponse = Any
SongkickLivestreamsParams = TypedDict('SongkickLivestreamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SongkickMediaResponse = Any
SongkickMediaParams = TypedDict('SongkickMediaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': Required[Literal['photo', 'video']],
    'id': Required[str],
}, total=False)

SongkickMetrosResponse = Any
SongkickMetrosParams = TypedDict('SongkickMetrosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SongkickMetroCalendarResponse = Any
SongkickMetroCalendarParams = TypedDict('SongkickMetroCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'metro': Required[str],
    'genre': NotRequired[Literal['rock', 'comedy', 'pop', 'hip-hop', 'r-and-b', 'indie-alternative', 'electronic', 'country', 'classical', 'metal', 'latin', 'folk', 'jazz', 'funk-soul', 'reggae']],
    'period': NotRequired[str],
    'min_date': NotRequired[str],
    'max_date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SongkickSearchResponse = Any
SongkickSearchParams = TypedDict('SongkickSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'type': NotRequired[Literal['events', 'past_events', 'artists', 'venues', 'cities']],
    'page': NotRequired[int],
}, total=False)

SongkickSitemapResponse = Any
SongkickSitemapParams = TypedDict('SongkickSitemapParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SongkickSitemapFileResponse = Any
SongkickSitemapFileParams = TypedDict('SongkickSitemapFileParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

SongkickSuggestionsResponse = Any
SongkickSuggestionsParams = TypedDict('SongkickSuggestionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

SongkickVenueCalendarResponse = Any
SongkickVenueCalendarParams = TypedDict('SongkickVenueCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'venue': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickVenueGigographyResponse = Any
SongkickVenueGigographyParams = TypedDict('SongkickVenueGigographyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'venue': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickVenueResponse = Any
SongkickVenueParams = TypedDict('SongkickVenueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'venue': Required[str],
}, total=False)

class SongkickGroup:
    @overload
    def artist_calendar(self, **params: Unpack[SongkickArtistCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def artist_calendar(self, **params: Unpack[SongkickArtistCalendarTextResponseParams]) -> str: ...
    @overload
    def artist_calendar(self, **params: Unpack[SongkickArtistCalendarDefaultParams]) -> SongkickArtistCalendarResponse: ...
    @overload
    def artist_gigography(self, **params: Unpack[SongkickArtistGigographyStreamParams]) -> BinaryIO: ...
    @overload
    def artist_gigography(self, **params: Unpack[SongkickArtistGigographyTextResponseParams]) -> str: ...
    @overload
    def artist_gigography(self, **params: Unpack[SongkickArtistGigographyDefaultParams]) -> SongkickArtistGigographyResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[SongkickLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[SongkickLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[SongkickLeaderboardDefaultParams]) -> SongkickLeaderboardResponse: ...
    @overload
    def artist_media(self, **params: Unpack[SongkickArtistMediaStreamParams]) -> BinaryIO: ...
    @overload
    def artist_media(self, **params: Unpack[SongkickArtistMediaTextResponseParams]) -> str: ...
    @overload
    def artist_media(self, **params: Unpack[SongkickArtistMediaDefaultParams]) -> SongkickArtistMediaResponse: ...
    @overload
    def artist(self, **params: Unpack[SongkickArtistStreamParams]) -> BinaryIO: ...
    @overload
    def artist(self, **params: Unpack[SongkickArtistTextResponseParams]) -> str: ...
    @overload
    def artist(self, **params: Unpack[SongkickArtistDefaultParams]) -> SongkickArtistResponse: ...
    @overload
    def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsStreamParams]) -> BinaryIO: ...
    @overload
    def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsTextResponseParams]) -> str: ...
    @overload
    def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsDefaultParams]) -> SongkickSimilarConcertsResponse: ...
    @overload
    def event(self, **params: Unpack[SongkickEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[SongkickEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[SongkickEventDefaultParams]) -> SongkickEventResponse: ...
    @overload
    def festivals(self, **params: Unpack[SongkickFestivalsStreamParams]) -> BinaryIO: ...
    @overload
    def festivals(self, **params: Unpack[SongkickFestivalsTextResponseParams]) -> str: ...
    @overload
    def festivals(self, **params: Unpack[SongkickFestivalsDefaultParams]) -> SongkickFestivalsResponse: ...
    @overload
    def festival(self, **params: Unpack[SongkickFestivalStreamParams]) -> BinaryIO: ...
    @overload
    def festival(self, **params: Unpack[SongkickFestivalTextResponseParams]) -> str: ...
    @overload
    def festival(self, **params: Unpack[SongkickFestivalDefaultParams]) -> SongkickFestivalResponse: ...
    @overload
    def filters(self, **params: Unpack[SongkickFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[SongkickFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[SongkickFiltersDefaultParams]) -> SongkickFiltersResponse: ...
    @overload
    def genre_guide(self, **params: Unpack[SongkickGenreGuideStreamParams]) -> BinaryIO: ...
    @overload
    def genre_guide(self, **params: Unpack[SongkickGenreGuideTextResponseParams]) -> str: ...
    @overload
    def genre_guide(self, **params: Unpack[SongkickGenreGuideDefaultParams]) -> SongkickGenreGuideResponse: ...
    @overload
    def livestreams(self, **params: Unpack[SongkickLivestreamsStreamParams]) -> BinaryIO: ...
    @overload
    def livestreams(self, **params: Unpack[SongkickLivestreamsTextResponseParams]) -> str: ...
    @overload
    def livestreams(self, **params: Unpack[SongkickLivestreamsDefaultParams]) -> SongkickLivestreamsResponse: ...
    @overload
    def media(self, **params: Unpack[SongkickMediaStreamParams]) -> BinaryIO: ...
    @overload
    def media(self, **params: Unpack[SongkickMediaTextResponseParams]) -> str: ...
    @overload
    def media(self, **params: Unpack[SongkickMediaDefaultParams]) -> SongkickMediaResponse: ...
    @overload
    def metros(self, **params: Unpack[SongkickMetrosStreamParams]) -> BinaryIO: ...
    @overload
    def metros(self, **params: Unpack[SongkickMetrosTextResponseParams]) -> str: ...
    @overload
    def metros(self, **params: Unpack[SongkickMetrosDefaultParams]) -> SongkickMetrosResponse: ...
    @overload
    def metro_calendar(self, **params: Unpack[SongkickMetroCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def metro_calendar(self, **params: Unpack[SongkickMetroCalendarTextResponseParams]) -> str: ...
    @overload
    def metro_calendar(self, **params: Unpack[SongkickMetroCalendarDefaultParams]) -> SongkickMetroCalendarResponse: ...
    @overload
    def search(self, **params: Unpack[SongkickSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SongkickSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SongkickSearchDefaultParams]) -> SongkickSearchResponse: ...
    @overload
    def sitemap(self, **params: Unpack[SongkickSitemapStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap(self, **params: Unpack[SongkickSitemapTextResponseParams]) -> str: ...
    @overload
    def sitemap(self, **params: Unpack[SongkickSitemapDefaultParams]) -> SongkickSitemapResponse: ...
    @overload
    def sitemap_file(self, **params: Unpack[SongkickSitemapFileStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_file(self, **params: Unpack[SongkickSitemapFileTextResponseParams]) -> str: ...
    @overload
    def sitemap_file(self, **params: Unpack[SongkickSitemapFileDefaultParams]) -> SongkickSitemapFileResponse: ...
    @overload
    def suggestions(self, **params: Unpack[SongkickSuggestionsStreamParams]) -> BinaryIO: ...
    @overload
    def suggestions(self, **params: Unpack[SongkickSuggestionsTextResponseParams]) -> str: ...
    @overload
    def suggestions(self, **params: Unpack[SongkickSuggestionsDefaultParams]) -> SongkickSuggestionsResponse: ...
    @overload
    def venue_calendar(self, **params: Unpack[SongkickVenueCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def venue_calendar(self, **params: Unpack[SongkickVenueCalendarTextResponseParams]) -> str: ...
    @overload
    def venue_calendar(self, **params: Unpack[SongkickVenueCalendarDefaultParams]) -> SongkickVenueCalendarResponse: ...
    @overload
    def venue_gigography(self, **params: Unpack[SongkickVenueGigographyStreamParams]) -> BinaryIO: ...
    @overload
    def venue_gigography(self, **params: Unpack[SongkickVenueGigographyTextResponseParams]) -> str: ...
    @overload
    def venue_gigography(self, **params: Unpack[SongkickVenueGigographyDefaultParams]) -> SongkickVenueGigographyResponse: ...
    @overload
    def venue(self, **params: Unpack[SongkickVenueStreamParams]) -> BinaryIO: ...
    @overload
    def venue(self, **params: Unpack[SongkickVenueTextResponseParams]) -> str: ...
    @overload
    def venue(self, **params: Unpack[SongkickVenueDefaultParams]) -> SongkickVenueResponse: ...

OperationId = Literal[
    'songkick-artist-calendar',
    'songkick-artist-gigography',
    'songkick-leaderboard',
    'songkick-artist-media',
    'songkick-artist',
    'songkick-similar-concerts',
    'songkick-event',
    'songkick-festivals',
    'songkick-festival',
    'songkick-filters',
    'songkick-genre-guide',
    'songkick-livestreams',
    'songkick-media',
    'songkick-metros',
    'songkick-metro-calendar',
    'songkick-search',
    'songkick-sitemap',
    'songkick-sitemap-file',
    'songkick-suggestions',
    'songkick-venue-calendar',
    'songkick-venue-gigography',
    'songkick-venue',
]

class CrawloraClient:
    songkick: SongkickGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-artist-calendar'],
        params: SongkickArtistCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickArtistCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-artist-gigography'],
        params: SongkickArtistGigographyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickArtistGigographyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-leaderboard'],
        params: SongkickLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickLeaderboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-artist-media'],
        params: SongkickArtistMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickArtistMediaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-artist'],
        params: SongkickArtistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickArtistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-similar-concerts'],
        params: SongkickSimilarConcertsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSimilarConcertsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-event'],
        params: SongkickEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-festivals'],
        params: SongkickFestivalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickFestivalsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-festival'],
        params: SongkickFestivalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickFestivalResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-filters'],
        params: SongkickFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-genre-guide'],
        params: SongkickGenreGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickGenreGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-livestreams'],
        params: SongkickLivestreamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickLivestreamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-media'],
        params: SongkickMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickMediaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-metros'],
        params: SongkickMetrosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickMetrosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-metro-calendar'],
        params: SongkickMetroCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickMetroCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-search'],
        params: SongkickSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-sitemap'],
        params: SongkickSitemapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSitemapResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-sitemap-file'],
        params: SongkickSitemapFileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSitemapFileResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-suggestions'],
        params: SongkickSuggestionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSuggestionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-venue-calendar'],
        params: SongkickVenueCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickVenueCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-venue-gigography'],
        params: SongkickVenueGigographyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickVenueGigographyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['songkick-venue'],
        params: SongkickVenueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickVenueResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-artist-calendar'],
        params: SongkickArtistCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickArtistCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-artist-gigography'],
        params: SongkickArtistGigographyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickArtistGigographyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-leaderboard'],
        params: SongkickLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickLeaderboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-artist-media'],
        params: SongkickArtistMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickArtistMediaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-artist'],
        params: SongkickArtistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickArtistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-similar-concerts'],
        params: SongkickSimilarConcertsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSimilarConcertsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-event'],
        params: SongkickEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-festivals'],
        params: SongkickFestivalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickFestivalsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-festival'],
        params: SongkickFestivalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickFestivalResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-filters'],
        params: SongkickFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-genre-guide'],
        params: SongkickGenreGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickGenreGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-livestreams'],
        params: SongkickLivestreamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickLivestreamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-media'],
        params: SongkickMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickMediaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-metros'],
        params: SongkickMetrosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickMetrosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-metro-calendar'],
        params: SongkickMetroCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickMetroCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-search'],
        params: SongkickSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-sitemap'],
        params: SongkickSitemapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSitemapResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-sitemap-file'],
        params: SongkickSitemapFileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSitemapFileResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-suggestions'],
        params: SongkickSuggestionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickSuggestionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-venue-calendar'],
        params: SongkickVenueCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickVenueCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-venue-gigography'],
        params: SongkickVenueGigographyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickVenueGigographyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['songkick-venue'],
        params: SongkickVenueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SongkickVenueResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SongkickClient(CrawloraClient):
    def __enter__(self) -> SongkickClient: ...
    @overload
    def artist_calendar(self, **params: Unpack[SongkickArtistCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def artist_calendar(self, **params: Unpack[SongkickArtistCalendarTextResponseParams]) -> str: ...
    @overload
    def artist_calendar(self, **params: Unpack[SongkickArtistCalendarDefaultParams]) -> SongkickArtistCalendarResponse: ...
    @overload
    def artist_gigography(self, **params: Unpack[SongkickArtistGigographyStreamParams]) -> BinaryIO: ...
    @overload
    def artist_gigography(self, **params: Unpack[SongkickArtistGigographyTextResponseParams]) -> str: ...
    @overload
    def artist_gigography(self, **params: Unpack[SongkickArtistGigographyDefaultParams]) -> SongkickArtistGigographyResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[SongkickLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[SongkickLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[SongkickLeaderboardDefaultParams]) -> SongkickLeaderboardResponse: ...
    @overload
    def artist_media(self, **params: Unpack[SongkickArtistMediaStreamParams]) -> BinaryIO: ...
    @overload
    def artist_media(self, **params: Unpack[SongkickArtistMediaTextResponseParams]) -> str: ...
    @overload
    def artist_media(self, **params: Unpack[SongkickArtistMediaDefaultParams]) -> SongkickArtistMediaResponse: ...
    @overload
    def artist(self, **params: Unpack[SongkickArtistStreamParams]) -> BinaryIO: ...
    @overload
    def artist(self, **params: Unpack[SongkickArtistTextResponseParams]) -> str: ...
    @overload
    def artist(self, **params: Unpack[SongkickArtistDefaultParams]) -> SongkickArtistResponse: ...
    @overload
    def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsStreamParams]) -> BinaryIO: ...
    @overload
    def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsTextResponseParams]) -> str: ...
    @overload
    def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsDefaultParams]) -> SongkickSimilarConcertsResponse: ...
    @overload
    def event(self, **params: Unpack[SongkickEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[SongkickEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[SongkickEventDefaultParams]) -> SongkickEventResponse: ...
    @overload
    def festivals(self, **params: Unpack[SongkickFestivalsStreamParams]) -> BinaryIO: ...
    @overload
    def festivals(self, **params: Unpack[SongkickFestivalsTextResponseParams]) -> str: ...
    @overload
    def festivals(self, **params: Unpack[SongkickFestivalsDefaultParams]) -> SongkickFestivalsResponse: ...
    @overload
    def festival(self, **params: Unpack[SongkickFestivalStreamParams]) -> BinaryIO: ...
    @overload
    def festival(self, **params: Unpack[SongkickFestivalTextResponseParams]) -> str: ...
    @overload
    def festival(self, **params: Unpack[SongkickFestivalDefaultParams]) -> SongkickFestivalResponse: ...
    @overload
    def filters(self, **params: Unpack[SongkickFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[SongkickFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[SongkickFiltersDefaultParams]) -> SongkickFiltersResponse: ...
    @overload
    def genre_guide(self, **params: Unpack[SongkickGenreGuideStreamParams]) -> BinaryIO: ...
    @overload
    def genre_guide(self, **params: Unpack[SongkickGenreGuideTextResponseParams]) -> str: ...
    @overload
    def genre_guide(self, **params: Unpack[SongkickGenreGuideDefaultParams]) -> SongkickGenreGuideResponse: ...
    @overload
    def livestreams(self, **params: Unpack[SongkickLivestreamsStreamParams]) -> BinaryIO: ...
    @overload
    def livestreams(self, **params: Unpack[SongkickLivestreamsTextResponseParams]) -> str: ...
    @overload
    def livestreams(self, **params: Unpack[SongkickLivestreamsDefaultParams]) -> SongkickLivestreamsResponse: ...
    @overload
    def media(self, **params: Unpack[SongkickMediaStreamParams]) -> BinaryIO: ...
    @overload
    def media(self, **params: Unpack[SongkickMediaTextResponseParams]) -> str: ...
    @overload
    def media(self, **params: Unpack[SongkickMediaDefaultParams]) -> SongkickMediaResponse: ...
    @overload
    def metros(self, **params: Unpack[SongkickMetrosStreamParams]) -> BinaryIO: ...
    @overload
    def metros(self, **params: Unpack[SongkickMetrosTextResponseParams]) -> str: ...
    @overload
    def metros(self, **params: Unpack[SongkickMetrosDefaultParams]) -> SongkickMetrosResponse: ...
    @overload
    def metro_calendar(self, **params: Unpack[SongkickMetroCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def metro_calendar(self, **params: Unpack[SongkickMetroCalendarTextResponseParams]) -> str: ...
    @overload
    def metro_calendar(self, **params: Unpack[SongkickMetroCalendarDefaultParams]) -> SongkickMetroCalendarResponse: ...
    @overload
    def search(self, **params: Unpack[SongkickSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SongkickSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SongkickSearchDefaultParams]) -> SongkickSearchResponse: ...
    @overload
    def sitemap(self, **params: Unpack[SongkickSitemapStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap(self, **params: Unpack[SongkickSitemapTextResponseParams]) -> str: ...
    @overload
    def sitemap(self, **params: Unpack[SongkickSitemapDefaultParams]) -> SongkickSitemapResponse: ...
    @overload
    def sitemap_file(self, **params: Unpack[SongkickSitemapFileStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_file(self, **params: Unpack[SongkickSitemapFileTextResponseParams]) -> str: ...
    @overload
    def sitemap_file(self, **params: Unpack[SongkickSitemapFileDefaultParams]) -> SongkickSitemapFileResponse: ...
    @overload
    def suggestions(self, **params: Unpack[SongkickSuggestionsStreamParams]) -> BinaryIO: ...
    @overload
    def suggestions(self, **params: Unpack[SongkickSuggestionsTextResponseParams]) -> str: ...
    @overload
    def suggestions(self, **params: Unpack[SongkickSuggestionsDefaultParams]) -> SongkickSuggestionsResponse: ...
    @overload
    def venue_calendar(self, **params: Unpack[SongkickVenueCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def venue_calendar(self, **params: Unpack[SongkickVenueCalendarTextResponseParams]) -> str: ...
    @overload
    def venue_calendar(self, **params: Unpack[SongkickVenueCalendarDefaultParams]) -> SongkickVenueCalendarResponse: ...
    @overload
    def venue_gigography(self, **params: Unpack[SongkickVenueGigographyStreamParams]) -> BinaryIO: ...
    @overload
    def venue_gigography(self, **params: Unpack[SongkickVenueGigographyTextResponseParams]) -> str: ...
    @overload
    def venue_gigography(self, **params: Unpack[SongkickVenueGigographyDefaultParams]) -> SongkickVenueGigographyResponse: ...
    @overload
    def venue(self, **params: Unpack[SongkickVenueStreamParams]) -> BinaryIO: ...
    @overload
    def venue(self, **params: Unpack[SongkickVenueTextResponseParams]) -> str: ...
    @overload
    def venue(self, **params: Unpack[SongkickVenueDefaultParams]) -> SongkickVenueResponse: ...

class AsyncSongkickClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSongkickClient: ...
    songkick: _AsyncSongkickGroup
    @overload
    async def artist_calendar(self, **params: Unpack[SongkickArtistCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def artist_calendar(self, **params: Unpack[SongkickArtistCalendarTextResponseParams]) -> str: ...
    @overload
    async def artist_calendar(self, **params: Unpack[SongkickArtistCalendarDefaultParams]) -> SongkickArtistCalendarResponse: ...
    @overload
    async def artist_gigography(self, **params: Unpack[SongkickArtistGigographyStreamParams]) -> BinaryIO: ...
    @overload
    async def artist_gigography(self, **params: Unpack[SongkickArtistGigographyTextResponseParams]) -> str: ...
    @overload
    async def artist_gigography(self, **params: Unpack[SongkickArtistGigographyDefaultParams]) -> SongkickArtistGigographyResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[SongkickLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[SongkickLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[SongkickLeaderboardDefaultParams]) -> SongkickLeaderboardResponse: ...
    @overload
    async def artist_media(self, **params: Unpack[SongkickArtistMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def artist_media(self, **params: Unpack[SongkickArtistMediaTextResponseParams]) -> str: ...
    @overload
    async def artist_media(self, **params: Unpack[SongkickArtistMediaDefaultParams]) -> SongkickArtistMediaResponse: ...
    @overload
    async def artist(self, **params: Unpack[SongkickArtistStreamParams]) -> BinaryIO: ...
    @overload
    async def artist(self, **params: Unpack[SongkickArtistTextResponseParams]) -> str: ...
    @overload
    async def artist(self, **params: Unpack[SongkickArtistDefaultParams]) -> SongkickArtistResponse: ...
    @overload
    async def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsStreamParams]) -> BinaryIO: ...
    @overload
    async def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsTextResponseParams]) -> str: ...
    @overload
    async def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsDefaultParams]) -> SongkickSimilarConcertsResponse: ...
    @overload
    async def event(self, **params: Unpack[SongkickEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[SongkickEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[SongkickEventDefaultParams]) -> SongkickEventResponse: ...
    @overload
    async def festivals(self, **params: Unpack[SongkickFestivalsStreamParams]) -> BinaryIO: ...
    @overload
    async def festivals(self, **params: Unpack[SongkickFestivalsTextResponseParams]) -> str: ...
    @overload
    async def festivals(self, **params: Unpack[SongkickFestivalsDefaultParams]) -> SongkickFestivalsResponse: ...
    @overload
    async def festival(self, **params: Unpack[SongkickFestivalStreamParams]) -> BinaryIO: ...
    @overload
    async def festival(self, **params: Unpack[SongkickFestivalTextResponseParams]) -> str: ...
    @overload
    async def festival(self, **params: Unpack[SongkickFestivalDefaultParams]) -> SongkickFestivalResponse: ...
    @overload
    async def filters(self, **params: Unpack[SongkickFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[SongkickFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[SongkickFiltersDefaultParams]) -> SongkickFiltersResponse: ...
    @overload
    async def genre_guide(self, **params: Unpack[SongkickGenreGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def genre_guide(self, **params: Unpack[SongkickGenreGuideTextResponseParams]) -> str: ...
    @overload
    async def genre_guide(self, **params: Unpack[SongkickGenreGuideDefaultParams]) -> SongkickGenreGuideResponse: ...
    @overload
    async def livestreams(self, **params: Unpack[SongkickLivestreamsStreamParams]) -> BinaryIO: ...
    @overload
    async def livestreams(self, **params: Unpack[SongkickLivestreamsTextResponseParams]) -> str: ...
    @overload
    async def livestreams(self, **params: Unpack[SongkickLivestreamsDefaultParams]) -> SongkickLivestreamsResponse: ...
    @overload
    async def media(self, **params: Unpack[SongkickMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def media(self, **params: Unpack[SongkickMediaTextResponseParams]) -> str: ...
    @overload
    async def media(self, **params: Unpack[SongkickMediaDefaultParams]) -> SongkickMediaResponse: ...
    @overload
    async def metros(self, **params: Unpack[SongkickMetrosStreamParams]) -> BinaryIO: ...
    @overload
    async def metros(self, **params: Unpack[SongkickMetrosTextResponseParams]) -> str: ...
    @overload
    async def metros(self, **params: Unpack[SongkickMetrosDefaultParams]) -> SongkickMetrosResponse: ...
    @overload
    async def metro_calendar(self, **params: Unpack[SongkickMetroCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def metro_calendar(self, **params: Unpack[SongkickMetroCalendarTextResponseParams]) -> str: ...
    @overload
    async def metro_calendar(self, **params: Unpack[SongkickMetroCalendarDefaultParams]) -> SongkickMetroCalendarResponse: ...
    @overload
    async def search(self, **params: Unpack[SongkickSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SongkickSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SongkickSearchDefaultParams]) -> SongkickSearchResponse: ...
    @overload
    async def sitemap(self, **params: Unpack[SongkickSitemapStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap(self, **params: Unpack[SongkickSitemapTextResponseParams]) -> str: ...
    @overload
    async def sitemap(self, **params: Unpack[SongkickSitemapDefaultParams]) -> SongkickSitemapResponse: ...
    @overload
    async def sitemap_file(self, **params: Unpack[SongkickSitemapFileStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_file(self, **params: Unpack[SongkickSitemapFileTextResponseParams]) -> str: ...
    @overload
    async def sitemap_file(self, **params: Unpack[SongkickSitemapFileDefaultParams]) -> SongkickSitemapFileResponse: ...
    @overload
    async def suggestions(self, **params: Unpack[SongkickSuggestionsStreamParams]) -> BinaryIO: ...
    @overload
    async def suggestions(self, **params: Unpack[SongkickSuggestionsTextResponseParams]) -> str: ...
    @overload
    async def suggestions(self, **params: Unpack[SongkickSuggestionsDefaultParams]) -> SongkickSuggestionsResponse: ...
    @overload
    async def venue_calendar(self, **params: Unpack[SongkickVenueCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_calendar(self, **params: Unpack[SongkickVenueCalendarTextResponseParams]) -> str: ...
    @overload
    async def venue_calendar(self, **params: Unpack[SongkickVenueCalendarDefaultParams]) -> SongkickVenueCalendarResponse: ...
    @overload
    async def venue_gigography(self, **params: Unpack[SongkickVenueGigographyStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_gigography(self, **params: Unpack[SongkickVenueGigographyTextResponseParams]) -> str: ...
    @overload
    async def venue_gigography(self, **params: Unpack[SongkickVenueGigographyDefaultParams]) -> SongkickVenueGigographyResponse: ...
    @overload
    async def venue(self, **params: Unpack[SongkickVenueStreamParams]) -> BinaryIO: ...
    @overload
    async def venue(self, **params: Unpack[SongkickVenueTextResponseParams]) -> str: ...
    @overload
    async def venue(self, **params: Unpack[SongkickVenueDefaultParams]) -> SongkickVenueResponse: ...

class _AsyncSongkickGroup:
    @overload
    async def artist_calendar(self, **params: Unpack[SongkickArtistCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def artist_calendar(self, **params: Unpack[SongkickArtistCalendarTextResponseParams]) -> str: ...
    @overload
    async def artist_calendar(self, **params: Unpack[SongkickArtistCalendarDefaultParams]) -> SongkickArtistCalendarResponse: ...
    @overload
    async def artist_gigography(self, **params: Unpack[SongkickArtistGigographyStreamParams]) -> BinaryIO: ...
    @overload
    async def artist_gigography(self, **params: Unpack[SongkickArtistGigographyTextResponseParams]) -> str: ...
    @overload
    async def artist_gigography(self, **params: Unpack[SongkickArtistGigographyDefaultParams]) -> SongkickArtistGigographyResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[SongkickLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[SongkickLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[SongkickLeaderboardDefaultParams]) -> SongkickLeaderboardResponse: ...
    @overload
    async def artist_media(self, **params: Unpack[SongkickArtistMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def artist_media(self, **params: Unpack[SongkickArtistMediaTextResponseParams]) -> str: ...
    @overload
    async def artist_media(self, **params: Unpack[SongkickArtistMediaDefaultParams]) -> SongkickArtistMediaResponse: ...
    @overload
    async def artist(self, **params: Unpack[SongkickArtistStreamParams]) -> BinaryIO: ...
    @overload
    async def artist(self, **params: Unpack[SongkickArtistTextResponseParams]) -> str: ...
    @overload
    async def artist(self, **params: Unpack[SongkickArtistDefaultParams]) -> SongkickArtistResponse: ...
    @overload
    async def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsStreamParams]) -> BinaryIO: ...
    @overload
    async def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsTextResponseParams]) -> str: ...
    @overload
    async def similar_concerts(self, **params: Unpack[SongkickSimilarConcertsDefaultParams]) -> SongkickSimilarConcertsResponse: ...
    @overload
    async def event(self, **params: Unpack[SongkickEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[SongkickEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[SongkickEventDefaultParams]) -> SongkickEventResponse: ...
    @overload
    async def festivals(self, **params: Unpack[SongkickFestivalsStreamParams]) -> BinaryIO: ...
    @overload
    async def festivals(self, **params: Unpack[SongkickFestivalsTextResponseParams]) -> str: ...
    @overload
    async def festivals(self, **params: Unpack[SongkickFestivalsDefaultParams]) -> SongkickFestivalsResponse: ...
    @overload
    async def festival(self, **params: Unpack[SongkickFestivalStreamParams]) -> BinaryIO: ...
    @overload
    async def festival(self, **params: Unpack[SongkickFestivalTextResponseParams]) -> str: ...
    @overload
    async def festival(self, **params: Unpack[SongkickFestivalDefaultParams]) -> SongkickFestivalResponse: ...
    @overload
    async def filters(self, **params: Unpack[SongkickFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[SongkickFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[SongkickFiltersDefaultParams]) -> SongkickFiltersResponse: ...
    @overload
    async def genre_guide(self, **params: Unpack[SongkickGenreGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def genre_guide(self, **params: Unpack[SongkickGenreGuideTextResponseParams]) -> str: ...
    @overload
    async def genre_guide(self, **params: Unpack[SongkickGenreGuideDefaultParams]) -> SongkickGenreGuideResponse: ...
    @overload
    async def livestreams(self, **params: Unpack[SongkickLivestreamsStreamParams]) -> BinaryIO: ...
    @overload
    async def livestreams(self, **params: Unpack[SongkickLivestreamsTextResponseParams]) -> str: ...
    @overload
    async def livestreams(self, **params: Unpack[SongkickLivestreamsDefaultParams]) -> SongkickLivestreamsResponse: ...
    @overload
    async def media(self, **params: Unpack[SongkickMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def media(self, **params: Unpack[SongkickMediaTextResponseParams]) -> str: ...
    @overload
    async def media(self, **params: Unpack[SongkickMediaDefaultParams]) -> SongkickMediaResponse: ...
    @overload
    async def metros(self, **params: Unpack[SongkickMetrosStreamParams]) -> BinaryIO: ...
    @overload
    async def metros(self, **params: Unpack[SongkickMetrosTextResponseParams]) -> str: ...
    @overload
    async def metros(self, **params: Unpack[SongkickMetrosDefaultParams]) -> SongkickMetrosResponse: ...
    @overload
    async def metro_calendar(self, **params: Unpack[SongkickMetroCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def metro_calendar(self, **params: Unpack[SongkickMetroCalendarTextResponseParams]) -> str: ...
    @overload
    async def metro_calendar(self, **params: Unpack[SongkickMetroCalendarDefaultParams]) -> SongkickMetroCalendarResponse: ...
    @overload
    async def search(self, **params: Unpack[SongkickSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SongkickSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SongkickSearchDefaultParams]) -> SongkickSearchResponse: ...
    @overload
    async def sitemap(self, **params: Unpack[SongkickSitemapStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap(self, **params: Unpack[SongkickSitemapTextResponseParams]) -> str: ...
    @overload
    async def sitemap(self, **params: Unpack[SongkickSitemapDefaultParams]) -> SongkickSitemapResponse: ...
    @overload
    async def sitemap_file(self, **params: Unpack[SongkickSitemapFileStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_file(self, **params: Unpack[SongkickSitemapFileTextResponseParams]) -> str: ...
    @overload
    async def sitemap_file(self, **params: Unpack[SongkickSitemapFileDefaultParams]) -> SongkickSitemapFileResponse: ...
    @overload
    async def suggestions(self, **params: Unpack[SongkickSuggestionsStreamParams]) -> BinaryIO: ...
    @overload
    async def suggestions(self, **params: Unpack[SongkickSuggestionsTextResponseParams]) -> str: ...
    @overload
    async def suggestions(self, **params: Unpack[SongkickSuggestionsDefaultParams]) -> SongkickSuggestionsResponse: ...
    @overload
    async def venue_calendar(self, **params: Unpack[SongkickVenueCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_calendar(self, **params: Unpack[SongkickVenueCalendarTextResponseParams]) -> str: ...
    @overload
    async def venue_calendar(self, **params: Unpack[SongkickVenueCalendarDefaultParams]) -> SongkickVenueCalendarResponse: ...
    @overload
    async def venue_gigography(self, **params: Unpack[SongkickVenueGigographyStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_gigography(self, **params: Unpack[SongkickVenueGigographyTextResponseParams]) -> str: ...
    @overload
    async def venue_gigography(self, **params: Unpack[SongkickVenueGigographyDefaultParams]) -> SongkickVenueGigographyResponse: ...
    @overload
    async def venue(self, **params: Unpack[SongkickVenueStreamParams]) -> BinaryIO: ...
    @overload
    async def venue(self, **params: Unpack[SongkickVenueTextResponseParams]) -> str: ...
    @overload
    async def venue(self, **params: Unpack[SongkickVenueDefaultParams]) -> SongkickVenueResponse: ...

SongkickArtistCalendarDefaultParams = TypedDict('SongkickArtistCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'artist': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickArtistCalendarTextResponseParams = TypedDict('SongkickArtistCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'artist': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickArtistCalendarStreamParams = TypedDict('SongkickArtistCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'artist': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickArtistGigographyDefaultParams = TypedDict('SongkickArtistGigographyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'artist': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickArtistGigographyTextResponseParams = TypedDict('SongkickArtistGigographyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'artist': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickArtistGigographyStreamParams = TypedDict('SongkickArtistGigographyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'artist': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickLeaderboardDefaultParams = TypedDict('SongkickLeaderboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'board': Required[Literal['trending_artists', 'popular_artists']],
    'page': NotRequired[int],
}, total=False)

SongkickLeaderboardTextResponseParams = TypedDict('SongkickLeaderboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'board': Required[Literal['trending_artists', 'popular_artists']],
    'page': NotRequired[int],
}, total=False)

SongkickLeaderboardStreamParams = TypedDict('SongkickLeaderboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'board': Required[Literal['trending_artists', 'popular_artists']],
    'page': NotRequired[int],
}, total=False)

SongkickArtistMediaDefaultParams = TypedDict('SongkickArtistMediaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'artist': Required[str],
    'kind': Required[Literal['photo', 'video']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SongkickArtistMediaTextResponseParams = TypedDict('SongkickArtistMediaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'artist': Required[str],
    'kind': Required[Literal['photo', 'video']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SongkickArtistMediaStreamParams = TypedDict('SongkickArtistMediaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'artist': Required[str],
    'kind': Required[Literal['photo', 'video']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SongkickArtistDefaultParams = TypedDict('SongkickArtistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'artist': Required[str],
}, total=False)

SongkickArtistTextResponseParams = TypedDict('SongkickArtistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'artist': Required[str],
}, total=False)

SongkickArtistStreamParams = TypedDict('SongkickArtistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'artist': Required[str],
}, total=False)

SongkickSimilarConcertsDefaultParams = TypedDict('SongkickSimilarConcertsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'artist': Required[str],
}, total=False)

SongkickSimilarConcertsTextResponseParams = TypedDict('SongkickSimilarConcertsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'artist': Required[str],
}, total=False)

SongkickSimilarConcertsStreamParams = TypedDict('SongkickSimilarConcertsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'artist': Required[str],
}, total=False)

SongkickEventDefaultParams = TypedDict('SongkickEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': Required[Literal['concert', 'festival', 'livestream']],
    'event': Required[str],
    'festival': NotRequired[str],
}, total=False)

SongkickEventTextResponseParams = TypedDict('SongkickEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': Required[Literal['concert', 'festival', 'livestream']],
    'event': Required[str],
    'festival': NotRequired[str],
}, total=False)

SongkickEventStreamParams = TypedDict('SongkickEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': Required[Literal['concert', 'festival', 'livestream']],
    'event': Required[str],
    'festival': NotRequired[str],
}, total=False)

SongkickFestivalsDefaultParams = TypedDict('SongkickFestivalsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
}, total=False)

SongkickFestivalsTextResponseParams = TypedDict('SongkickFestivalsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
}, total=False)

SongkickFestivalsStreamParams = TypedDict('SongkickFestivalsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
}, total=False)

SongkickFestivalDefaultParams = TypedDict('SongkickFestivalDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'festival': Required[str],
}, total=False)

SongkickFestivalTextResponseParams = TypedDict('SongkickFestivalTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'festival': Required[str],
}, total=False)

SongkickFestivalStreamParams = TypedDict('SongkickFestivalStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'festival': Required[str],
}, total=False)

SongkickFiltersDefaultParams = TypedDict('SongkickFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SongkickFiltersTextResponseParams = TypedDict('SongkickFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SongkickFiltersStreamParams = TypedDict('SongkickFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SongkickGenreGuideDefaultParams = TypedDict('SongkickGenreGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'genre': Required[Literal['rock', 'hip-hop', 'pop', 'metal', 'electronic', 'country', 'comedy']],
}, total=False)

SongkickGenreGuideTextResponseParams = TypedDict('SongkickGenreGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'genre': Required[Literal['rock', 'hip-hop', 'pop', 'metal', 'electronic', 'country', 'comedy']],
}, total=False)

SongkickGenreGuideStreamParams = TypedDict('SongkickGenreGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'genre': Required[Literal['rock', 'hip-hop', 'pop', 'metal', 'electronic', 'country', 'comedy']],
}, total=False)

SongkickLivestreamsDefaultParams = TypedDict('SongkickLivestreamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SongkickLivestreamsTextResponseParams = TypedDict('SongkickLivestreamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SongkickLivestreamsStreamParams = TypedDict('SongkickLivestreamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SongkickMediaDefaultParams = TypedDict('SongkickMediaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': Required[Literal['photo', 'video']],
    'id': Required[str],
}, total=False)

SongkickMediaTextResponseParams = TypedDict('SongkickMediaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': Required[Literal['photo', 'video']],
    'id': Required[str],
}, total=False)

SongkickMediaStreamParams = TypedDict('SongkickMediaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': Required[Literal['photo', 'video']],
    'id': Required[str],
}, total=False)

SongkickMetrosDefaultParams = TypedDict('SongkickMetrosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SongkickMetrosTextResponseParams = TypedDict('SongkickMetrosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SongkickMetrosStreamParams = TypedDict('SongkickMetrosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SongkickMetroCalendarDefaultParams = TypedDict('SongkickMetroCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'metro': Required[str],
    'genre': NotRequired[Literal['rock', 'comedy', 'pop', 'hip-hop', 'r-and-b', 'indie-alternative', 'electronic', 'country', 'classical', 'metal', 'latin', 'folk', 'jazz', 'funk-soul', 'reggae']],
    'period': NotRequired[str],
    'min_date': NotRequired[str],
    'max_date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SongkickMetroCalendarTextResponseParams = TypedDict('SongkickMetroCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'metro': Required[str],
    'genre': NotRequired[Literal['rock', 'comedy', 'pop', 'hip-hop', 'r-and-b', 'indie-alternative', 'electronic', 'country', 'classical', 'metal', 'latin', 'folk', 'jazz', 'funk-soul', 'reggae']],
    'period': NotRequired[str],
    'min_date': NotRequired[str],
    'max_date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SongkickMetroCalendarStreamParams = TypedDict('SongkickMetroCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'metro': Required[str],
    'genre': NotRequired[Literal['rock', 'comedy', 'pop', 'hip-hop', 'r-and-b', 'indie-alternative', 'electronic', 'country', 'classical', 'metal', 'latin', 'folk', 'jazz', 'funk-soul', 'reggae']],
    'period': NotRequired[str],
    'min_date': NotRequired[str],
    'max_date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SongkickSearchDefaultParams = TypedDict('SongkickSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'type': NotRequired[Literal['events', 'past_events', 'artists', 'venues', 'cities']],
    'page': NotRequired[int],
}, total=False)

SongkickSearchTextResponseParams = TypedDict('SongkickSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'type': NotRequired[Literal['events', 'past_events', 'artists', 'venues', 'cities']],
    'page': NotRequired[int],
}, total=False)

SongkickSearchStreamParams = TypedDict('SongkickSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'type': NotRequired[Literal['events', 'past_events', 'artists', 'venues', 'cities']],
    'page': NotRequired[int],
}, total=False)

SongkickSitemapDefaultParams = TypedDict('SongkickSitemapDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SongkickSitemapTextResponseParams = TypedDict('SongkickSitemapTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SongkickSitemapStreamParams = TypedDict('SongkickSitemapStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SongkickSitemapFileDefaultParams = TypedDict('SongkickSitemapFileDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

SongkickSitemapFileTextResponseParams = TypedDict('SongkickSitemapFileTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

SongkickSitemapFileStreamParams = TypedDict('SongkickSitemapFileStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

SongkickSuggestionsDefaultParams = TypedDict('SongkickSuggestionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

SongkickSuggestionsTextResponseParams = TypedDict('SongkickSuggestionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

SongkickSuggestionsStreamParams = TypedDict('SongkickSuggestionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

SongkickVenueCalendarDefaultParams = TypedDict('SongkickVenueCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'venue': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickVenueCalendarTextResponseParams = TypedDict('SongkickVenueCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'venue': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickVenueCalendarStreamParams = TypedDict('SongkickVenueCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'venue': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickVenueGigographyDefaultParams = TypedDict('SongkickVenueGigographyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'venue': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickVenueGigographyTextResponseParams = TypedDict('SongkickVenueGigographyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'venue': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickVenueGigographyStreamParams = TypedDict('SongkickVenueGigographyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'venue': Required[str],
    'page': NotRequired[int],
}, total=False)

SongkickVenueDefaultParams = TypedDict('SongkickVenueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'venue': Required[str],
}, total=False)

SongkickVenueTextResponseParams = TypedDict('SongkickVenueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'venue': Required[str],
}, total=False)

SongkickVenueStreamParams = TypedDict('SongkickVenueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'venue': Required[str],
}, total=False)
