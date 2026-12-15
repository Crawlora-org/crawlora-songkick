import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SongkickClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  artistCalendar(params: OperationParamsMap["songkick-artist-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  artistGigography(params: OperationParamsMap["songkick-artist-gigography"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leaderboard(params: OperationParamsMap["songkick-leaderboard"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  artistMedia(params: OperationParamsMap["songkick-artist-media"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  artist(params: OperationParamsMap["songkick-artist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  similarConcerts(params: OperationParamsMap["songkick-similar-concerts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["songkick-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  festivals(params?: OperationParamsMap["songkick-festivals"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  festival(params: OperationParamsMap["songkick-festival"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["songkick-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  genreGuide(params: OperationParamsMap["songkick-genre-guide"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  livestreams(params?: OperationParamsMap["songkick-livestreams"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  media(params: OperationParamsMap["songkick-media"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  metros(params?: OperationParamsMap["songkick-metros"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  metroCalendar(params: OperationParamsMap["songkick-metro-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["songkick-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemap(params?: OperationParamsMap["songkick-sitemap"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemapFile(params: OperationParamsMap["songkick-sitemap-file"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggestions(params: OperationParamsMap["songkick-suggestions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venueCalendar(params: OperationParamsMap["songkick-venue-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venueGigography(params: OperationParamsMap["songkick-venue-gigography"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venue(params: OperationParamsMap["songkick-venue"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  artistCalendar(params: OperationParamsMap["songkick-artist-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  artistGigography(params: OperationParamsMap["songkick-artist-gigography"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leaderboard(params: OperationParamsMap["songkick-leaderboard"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  artistMedia(params: OperationParamsMap["songkick-artist-media"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  artist(params: OperationParamsMap["songkick-artist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  similarConcerts(params: OperationParamsMap["songkick-similar-concerts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["songkick-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  festivals(params?: OperationParamsMap["songkick-festivals"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  festival(params: OperationParamsMap["songkick-festival"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["songkick-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  genreGuide(params: OperationParamsMap["songkick-genre-guide"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  livestreams(params?: OperationParamsMap["songkick-livestreams"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  media(params: OperationParamsMap["songkick-media"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  metros(params?: OperationParamsMap["songkick-metros"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  metroCalendar(params: OperationParamsMap["songkick-metro-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["songkick-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemap(params?: OperationParamsMap["songkick-sitemap"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemapFile(params: OperationParamsMap["songkick-sitemap-file"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggestions(params: OperationParamsMap["songkick-suggestions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venueCalendar(params: OperationParamsMap["songkick-venue-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venueGigography(params: OperationParamsMap["songkick-venue-gigography"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venue(params: OperationParamsMap["songkick-venue"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  artistCalendar(...args: OperationRequestArgs<"songkick-artist-calendar">): Promise<OperationResponseMap["songkick-artist-calendar"]>;
  artistGigography(...args: OperationRequestArgs<"songkick-artist-gigography">): Promise<OperationResponseMap["songkick-artist-gigography"]>;
  leaderboard(...args: OperationRequestArgs<"songkick-leaderboard">): Promise<OperationResponseMap["songkick-leaderboard"]>;
  artistMedia(...args: OperationRequestArgs<"songkick-artist-media">): Promise<OperationResponseMap["songkick-artist-media"]>;
  artist(...args: OperationRequestArgs<"songkick-artist">): Promise<OperationResponseMap["songkick-artist"]>;
  similarConcerts(...args: OperationRequestArgs<"songkick-similar-concerts">): Promise<OperationResponseMap["songkick-similar-concerts"]>;
  event(...args: OperationRequestArgs<"songkick-event">): Promise<OperationResponseMap["songkick-event"]>;
  festivals(...args: OperationRequestArgs<"songkick-festivals">): Promise<OperationResponseMap["songkick-festivals"]>;
  festival(...args: OperationRequestArgs<"songkick-festival">): Promise<OperationResponseMap["songkick-festival"]>;
  filters(...args: OperationRequestArgs<"songkick-filters">): Promise<OperationResponseMap["songkick-filters"]>;
  genreGuide(...args: OperationRequestArgs<"songkick-genre-guide">): Promise<OperationResponseMap["songkick-genre-guide"]>;
  livestreams(...args: OperationRequestArgs<"songkick-livestreams">): Promise<OperationResponseMap["songkick-livestreams"]>;
  media(...args: OperationRequestArgs<"songkick-media">): Promise<OperationResponseMap["songkick-media"]>;
  metros(...args: OperationRequestArgs<"songkick-metros">): Promise<OperationResponseMap["songkick-metros"]>;
  metroCalendar(...args: OperationRequestArgs<"songkick-metro-calendar">): Promise<OperationResponseMap["songkick-metro-calendar"]>;
  search(...args: OperationRequestArgs<"songkick-search">): Promise<OperationResponseMap["songkick-search"]>;
  sitemap(...args: OperationRequestArgs<"songkick-sitemap">): Promise<OperationResponseMap["songkick-sitemap"]>;
  sitemapFile(...args: OperationRequestArgs<"songkick-sitemap-file">): Promise<OperationResponseMap["songkick-sitemap-file"]>;
  suggestions(...args: OperationRequestArgs<"songkick-suggestions">): Promise<OperationResponseMap["songkick-suggestions"]>;
  venueCalendar(...args: OperationRequestArgs<"songkick-venue-calendar">): Promise<OperationResponseMap["songkick-venue-calendar"]>;
  venueGigography(...args: OperationRequestArgs<"songkick-venue-gigography">): Promise<OperationResponseMap["songkick-venue-gigography"]>;
  venue(...args: OperationRequestArgs<"songkick-venue">): Promise<OperationResponseMap["songkick-venue"]>;
}
export { SongkickClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SongkickClient;
