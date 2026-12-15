import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SongkickClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-songkick-js/0.1.0" });
    this["artistCalendar"] = (...args) => this.request("songkick-artist-calendar", ...args);
    this["artistGigography"] = (...args) => this.request("songkick-artist-gigography", ...args);
    this["leaderboard"] = (...args) => this.request("songkick-leaderboard", ...args);
    this["artistMedia"] = (...args) => this.request("songkick-artist-media", ...args);
    this["artist"] = (...args) => this.request("songkick-artist", ...args);
    this["similarConcerts"] = (...args) => this.request("songkick-similar-concerts", ...args);
    this["event"] = (...args) => this.request("songkick-event", ...args);
    this["festivals"] = (...args) => this.request("songkick-festivals", ...args);
    this["festival"] = (...args) => this.request("songkick-festival", ...args);
    this["filters"] = (...args) => this.request("songkick-filters", ...args);
    this["genreGuide"] = (...args) => this.request("songkick-genre-guide", ...args);
    this["livestreams"] = (...args) => this.request("songkick-livestreams", ...args);
    this["media"] = (...args) => this.request("songkick-media", ...args);
    this["metros"] = (...args) => this.request("songkick-metros", ...args);
    this["metroCalendar"] = (...args) => this.request("songkick-metro-calendar", ...args);
    this["search"] = (...args) => this.request("songkick-search", ...args);
    this["sitemap"] = (...args) => this.request("songkick-sitemap", ...args);
    this["sitemapFile"] = (...args) => this.request("songkick-sitemap-file", ...args);
    this["suggestions"] = (...args) => this.request("songkick-suggestions", ...args);
    this["venueCalendar"] = (...args) => this.request("songkick-venue-calendar", ...args);
    this["venueGigography"] = (...args) => this.request("songkick-venue-gigography", ...args);
    this["venue"] = (...args) => this.request("songkick-venue", ...args);
  }
}

export { SongkickClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SongkickClient;
