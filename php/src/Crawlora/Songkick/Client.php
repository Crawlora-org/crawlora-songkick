<?php

declare(strict_types=1);

namespace Crawlora\Songkick;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'songkick';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 22;
    public const OPERATION_IDS = ["songkick-artist", "songkick-artist-calendar", "songkick-artist-gigography", "songkick-artist-media", "songkick-event", "songkick-festival", "songkick-festivals", "songkick-filters", "songkick-genre-guide", "songkick-leaderboard", "songkick-livestreams", "songkick-media", "songkick-metro-calendar", "songkick-metros", "songkick-search", "songkick-similar-concerts", "songkick-sitemap", "songkick-sitemap-file", "songkick-suggestions", "songkick-venue", "songkick-venue-calendar", "songkick-venue-gigography"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"songkick-artist": {"bodyParam": null, "bodyRequired": false, "id": "songkick-artist", "method": "GET", "params": [{"description": "Numeric artist ID or canonical slug from the Songkick artist URL", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}], "path": "/songkick/artists/profile", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-artist-calendar": {"bodyParam": null, "bodyRequired": false, "id": "songkick-artist-calendar", "method": "GET", "params": [{"description": "Numeric artist ID or canonical slug from the Songkick artist URL", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}, {"description": "Page number from the artist calendar", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/songkick/artists/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-artist-gigography": {"bodyParam": null, "bodyRequired": false, "id": "songkick-artist-gigography", "method": "GET", "params": [{"description": "Numeric artist ID or canonical slug from the Songkick artist URL", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/songkick/artists/gigography", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-artist-media": {"bodyParam": null, "bodyRequired": false, "id": "songkick-artist-media", "method": "GET", "params": [{"description": "Numeric artist ID or canonical slug from the Songkick artist URL", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}, {"description": "Media kind", "enum": ["photo", "video"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "photo"}, {"description": "Page beginning at one", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Page size. Defaults to four photos or two videos.", "in": "query", "maximum": 50, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/songkick/artists/media", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}, {"enum": ["photo", "video"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-event": {"bodyParam": null, "bodyRequired": false, "id": "songkick-event", "method": "GET", "params": [{"description": "Type of event URL", "enum": ["concert", "festival", "livestream"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "concert"}, {"description": "Numeric event ID or canonical slug", "in": "query", "name": "event", "required": true, "type": "string", "x-example": "43402127-radiohead-at-rac-arena"}, {"description": "Parent festival series ID or canonical slug required for a festival occurrence", "in": "query", "name": "festival", "type": "string"}], "path": "/songkick/events/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["concert", "festival", "livestream"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "event", "required": true, "type": "string"}, {"in": "query", "name": "festival", "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-festival": {"bodyParam": null, "bodyRequired": false, "id": "songkick-festival", "method": "GET", "params": [{"description": "Numeric series ID or canonical slug from the Songkick festival URL", "in": "query", "name": "festival", "required": true, "type": "string", "x-example": "3641331-american-express-presents-bst-hyde-park"}], "path": "/songkick/festivals/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "festival", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-festivals": {"bodyParam": null, "bodyRequired": false, "id": "songkick-festivals", "method": "GET", "params": [{"description": "Country slug advertised in the festival directory", "in": "query", "name": "country", "type": "string"}], "path": "/songkick/festivals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-filters": {"bodyParam": null, "bodyRequired": false, "id": "songkick-filters", "method": "GET", "params": [], "path": "/songkick/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "songkick-genre-guide": {"bodyParam": null, "bodyRequired": false, "id": "songkick-genre-guide", "method": "GET", "params": [{"description": "Published global genre guide value from songkick-filters", "enum": ["rock", "hip-hop", "pop", "metal", "electronic", "country", "comedy"], "in": "query", "name": "genre", "required": true, "type": "string", "x-example": "rock"}], "path": "/songkick/genres/guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rock", "hip-hop", "pop", "metal", "electronic", "country", "comedy"], "in": "query", "name": "genre", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "songkick-leaderboard", "method": "GET", "params": [{"description": "Artist leaderboard", "enum": ["trending_artists", "popular_artists"], "in": "query", "name": "board", "required": true, "type": "string", "x-example": "trending_artists"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/songkick/artists/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["trending_artists", "popular_artists"], "in": "query", "name": "board", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-livestreams": {"bodyParam": null, "bodyRequired": false, "id": "songkick-livestreams", "method": "GET", "params": [], "path": "/songkick/livestreams", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "songkick-media": {"bodyParam": null, "bodyRequired": false, "id": "songkick-media", "method": "GET", "params": [{"description": "Media kind", "enum": ["photo", "video"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "photo"}, {"description": "Numeric media ID from an artist gallery or preview", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "39580911"}], "path": "/songkick/media/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["photo", "video"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-metro-calendar": {"bodyParam": null, "bodyRequired": false, "id": "songkick-metro-calendar", "method": "GET", "params": [{"description": "Numeric metro ID or canonical slug from the metro index", "in": "query", "name": "metro", "required": true, "type": "string", "x-example": "24426-uk-london"}, {"description": "Genre selector", "enum": ["rock", "comedy", "pop", "hip-hop", "r-and-b", "indie-alternative", "electronic", "country", "classical", "metal", "latin", "folk", "jazz", "funk-soul", "reggae"], "in": "query", "name": "genre", "type": "string"}, {"description": "One of the currently published periods for this metro", "in": "query", "name": "period", "type": "string", "x-example": "this-weekend"}, {"description": "Inclusive first date in YYYY-MM-DD form", "in": "query", "name": "min_date", "type": "string"}, {"description": "Inclusive last date in YYYY-MM-DD form", "in": "query", "name": "max_date", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/songkick/metros/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "metro", "required": true, "type": "string"}, {"enum": ["rock", "comedy", "pop", "hip-hop", "r-and-b", "indie-alternative", "electronic", "country", "classical", "metal", "latin", "folk", "jazz", "funk-soul", "reggae"], "in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "min_date", "type": "string"}, {"in": "query", "name": "max_date", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-metros": {"bodyParam": null, "bodyRequired": false, "id": "songkick-metros", "method": "GET", "params": [], "path": "/songkick/metros", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "songkick-search": {"bodyParam": null, "bodyRequired": false, "id": "songkick-search", "method": "GET", "params": [{"description": "Search text", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "radiohead"}, {"description": "Result type. Omission or an empty value selects all results", "enum": ["events", "past_events", "artists", "venues", "cities"], "in": "query", "name": "type", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/songkick/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["events", "past_events", "artists", "venues", "cities"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-similar-concerts": {"bodyParam": null, "bodyRequired": false, "id": "songkick-similar-concerts", "method": "GET", "params": [{"description": "Artist ID from the sitemap or canonical ID and slug, such as 8-lola-ponce", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}], "path": "/songkick/concerts/similar-to", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-sitemap": {"bodyParam": null, "bodyRequired": false, "id": "songkick-sitemap", "method": "GET", "params": [], "path": "/songkick/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "songkick-sitemap-file": {"bodyParam": null, "bodyRequired": false, "id": "songkick-sitemap-file", "method": "GET", "params": [{"description": "Exact path from the published sitemap index, without the host", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/sitemap/artists.0.xml.gz"}], "path": "/songkick/sitemaps/file", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-suggestions": {"bodyParam": null, "bodyRequired": false, "id": "songkick-suggestions", "method": "GET", "params": [{"description": "Non-blank text from the public search box", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "radiohead"}], "path": "/songkick/suggestions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-venue": {"bodyParam": null, "bodyRequired": false, "id": "songkick-venue", "method": "GET", "params": [{"description": "Numeric venue ID or canonical slug from the Songkick venue URL", "in": "query", "name": "venue", "required": true, "type": "string", "x-example": "17522-o2-academy-brixton"}], "path": "/songkick/venues/profile", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-venue-calendar": {"bodyParam": null, "bodyRequired": false, "id": "songkick-venue-calendar", "method": "GET", "params": [{"description": "Numeric venue ID or canonical slug from the Songkick venue URL", "in": "query", "name": "venue", "required": true, "type": "string", "x-example": "17522-o2-academy-brixton"}, {"description": "Results page beginning at one", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/songkick/venues/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-venue-gigography": {"bodyParam": null, "bodyRequired": false, "id": "songkick-venue-gigography", "method": "GET", "params": [{"description": "Numeric venue ID or canonical slug from the Songkick venue URL", "in": "query", "name": "venue", "required": true, "type": "string", "x-example": "17522-o2-academy-brixton"}, {"description": "Results page beginning at one", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/songkick/venues/gigography", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-songkick-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function artist_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-artist-calendar", $params, $responseType);
    }
    public function artist_gigography(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-artist-gigography", $params, $responseType);
    }
    public function leaderboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-leaderboard", $params, $responseType);
    }
    public function artist_media(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-artist-media", $params, $responseType);
    }
    public function artist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-artist", $params, $responseType);
    }
    public function similar_concerts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-similar-concerts", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-event", $params, $responseType);
    }
    public function festivals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-festivals", $params, $responseType);
    }
    public function festival(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-festival", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-filters", $params, $responseType);
    }
    public function genre_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-genre-guide", $params, $responseType);
    }
    public function livestreams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-livestreams", $params, $responseType);
    }
    public function media(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-media", $params, $responseType);
    }
    public function metros(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-metros", $params, $responseType);
    }
    public function metro_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-metro-calendar", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-search", $params, $responseType);
    }
    public function sitemap(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-sitemap", $params, $responseType);
    }
    public function sitemap_file(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-sitemap-file", $params, $responseType);
    }
    public function suggestions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-suggestions", $params, $responseType);
    }
    public function venue_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-venue-calendar", $params, $responseType);
    }
    public function venue_gigography(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-venue-gigography", $params, $responseType);
    }
    public function venue(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("songkick-venue", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
