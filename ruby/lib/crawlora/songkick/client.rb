require "json"
require "net/http"
require "uri"

module Crawlora
  module Songkick
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"songkick-artist": {"bodyParam": null, "bodyRequired": false, "id": "songkick-artist", "method": "GET", "params": [{"description": "Numeric artist ID or canonical slug from the Songkick artist URL", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}], "path": "/songkick/artists/profile", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-artist-calendar": {"bodyParam": null, "bodyRequired": false, "id": "songkick-artist-calendar", "method": "GET", "params": [{"description": "Numeric artist ID or canonical slug from the Songkick artist URL", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}, {"description": "Page number from the artist calendar", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/songkick/artists/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-artist-gigography": {"bodyParam": null, "bodyRequired": false, "id": "songkick-artist-gigography", "method": "GET", "params": [{"description": "Numeric artist ID or canonical slug from the Songkick artist URL", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/songkick/artists/gigography", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-artist-media": {"bodyParam": null, "bodyRequired": false, "id": "songkick-artist-media", "method": "GET", "params": [{"description": "Numeric artist ID or canonical slug from the Songkick artist URL", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}, {"description": "Media kind", "enum": ["photo", "video"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "photo"}, {"description": "Page beginning at one", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Page size. Defaults to four photos or two videos.", "in": "query", "maximum": 50, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/songkick/artists/media", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}, {"enum": ["photo", "video"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-event": {"bodyParam": null, "bodyRequired": false, "id": "songkick-event", "method": "GET", "params": [{"description": "Type of event URL", "enum": ["concert", "festival", "livestream"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "concert"}, {"description": "Numeric event ID or canonical slug", "in": "query", "name": "event", "required": true, "type": "string", "x-example": "43402127-radiohead-at-rac-arena"}, {"description": "Parent festival series ID or canonical slug required for a festival occurrence", "in": "query", "name": "festival", "type": "string"}], "path": "/songkick/events/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["concert", "festival", "livestream"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "event", "required": true, "type": "string"}, {"in": "query", "name": "festival", "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-festival": {"bodyParam": null, "bodyRequired": false, "id": "songkick-festival", "method": "GET", "params": [{"description": "Numeric series ID or canonical slug from the Songkick festival URL", "in": "query", "name": "festival", "required": true, "type": "string", "x-example": "3641331-american-express-presents-bst-hyde-park"}], "path": "/songkick/festivals/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "festival", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-festivals": {"bodyParam": null, "bodyRequired": false, "id": "songkick-festivals", "method": "GET", "params": [{"description": "Country slug advertised in the festival directory", "in": "query", "name": "country", "type": "string"}], "path": "/songkick/festivals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-filters": {"bodyParam": null, "bodyRequired": false, "id": "songkick-filters", "method": "GET", "params": [], "path": "/songkick/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "songkick-genre-guide": {"bodyParam": null, "bodyRequired": false, "id": "songkick-genre-guide", "method": "GET", "params": [{"description": "Published global genre guide value from songkick-filters", "enum": ["rock", "hip-hop", "pop", "metal", "electronic", "country", "comedy"], "in": "query", "name": "genre", "required": true, "type": "string", "x-example": "rock"}], "path": "/songkick/genres/guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rock", "hip-hop", "pop", "metal", "electronic", "country", "comedy"], "in": "query", "name": "genre", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "songkick-leaderboard", "method": "GET", "params": [{"description": "Artist leaderboard", "enum": ["trending_artists", "popular_artists"], "in": "query", "name": "board", "required": true, "type": "string", "x-example": "trending_artists"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/songkick/artists/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["trending_artists", "popular_artists"], "in": "query", "name": "board", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-livestreams": {"bodyParam": null, "bodyRequired": false, "id": "songkick-livestreams", "method": "GET", "params": [], "path": "/songkick/livestreams", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "songkick-media": {"bodyParam": null, "bodyRequired": false, "id": "songkick-media", "method": "GET", "params": [{"description": "Media kind", "enum": ["photo", "video"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "photo"}, {"description": "Numeric media ID from an artist gallery or preview", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "39580911"}], "path": "/songkick/media/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["photo", "video"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-metro-calendar": {"bodyParam": null, "bodyRequired": false, "id": "songkick-metro-calendar", "method": "GET", "params": [{"description": "Numeric metro ID or canonical slug from the metro index", "in": "query", "name": "metro", "required": true, "type": "string", "x-example": "24426-uk-london"}, {"description": "Genre selector", "enum": ["rock", "comedy", "pop", "hip-hop", "r-and-b", "indie-alternative", "electronic", "country", "classical", "metal", "latin", "folk", "jazz", "funk-soul", "reggae"], "in": "query", "name": "genre", "type": "string"}, {"description": "One of the currently published periods for this metro", "in": "query", "name": "period", "type": "string", "x-example": "this-weekend"}, {"description": "Inclusive first date in YYYY-MM-DD form", "in": "query", "name": "min_date", "type": "string"}, {"description": "Inclusive last date in YYYY-MM-DD form", "in": "query", "name": "max_date", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/songkick/metros/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "metro", "required": true, "type": "string"}, {"enum": ["rock", "comedy", "pop", "hip-hop", "r-and-b", "indie-alternative", "electronic", "country", "classical", "metal", "latin", "folk", "jazz", "funk-soul", "reggae"], "in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "min_date", "type": "string"}, {"in": "query", "name": "max_date", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-metros": {"bodyParam": null, "bodyRequired": false, "id": "songkick-metros", "method": "GET", "params": [], "path": "/songkick/metros", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "songkick-search": {"bodyParam": null, "bodyRequired": false, "id": "songkick-search", "method": "GET", "params": [{"description": "Search text", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "radiohead"}, {"description": "Result type. Omission or an empty value selects all results", "enum": ["events", "past_events", "artists", "venues", "cities"], "in": "query", "name": "type", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/songkick/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["events", "past_events", "artists", "venues", "cities"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-similar-concerts": {"bodyParam": null, "bodyRequired": false, "id": "songkick-similar-concerts", "method": "GET", "params": [{"description": "Artist ID from the sitemap or canonical ID and slug, such as 8-lola-ponce", "in": "query", "name": "artist", "required": true, "type": "string", "x-example": "253846-radiohead"}], "path": "/songkick/concerts/similar-to", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "artist", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-sitemap": {"bodyParam": null, "bodyRequired": false, "id": "songkick-sitemap", "method": "GET", "params": [], "path": "/songkick/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "songkick-sitemap-file": {"bodyParam": null, "bodyRequired": false, "id": "songkick-sitemap-file", "method": "GET", "params": [{"description": "Exact path from the published sitemap index, without the host", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/sitemap/artists.0.xml.gz"}], "path": "/songkick/sitemaps/file", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-suggestions": {"bodyParam": null, "bodyRequired": false, "id": "songkick-suggestions", "method": "GET", "params": [{"description": "Non-blank text from the public search box", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "radiohead"}], "path": "/songkick/suggestions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-venue": {"bodyParam": null, "bodyRequired": false, "id": "songkick-venue", "method": "GET", "params": [{"description": "Numeric venue ID or canonical slug from the Songkick venue URL", "in": "query", "name": "venue", "required": true, "type": "string", "x-example": "17522-o2-academy-brixton"}], "path": "/songkick/venues/profile", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "songkick-venue-calendar": {"bodyParam": null, "bodyRequired": false, "id": "songkick-venue-calendar", "method": "GET", "params": [{"description": "Numeric venue ID or canonical slug from the Songkick venue URL", "in": "query", "name": "venue", "required": true, "type": "string", "x-example": "17522-o2-academy-brixton"}, {"description": "Results page beginning at one", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/songkick/venues/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "songkick-venue-gigography": {"bodyParam": null, "bodyRequired": false, "id": "songkick-venue-gigography", "method": "GET", "params": [{"description": "Numeric venue ID or canonical slug from the Songkick venue URL", "in": "query", "name": "venue", "required": true, "type": "string", "x-example": "17522-o2-academy-brixton"}, {"description": "Results page beginning at one", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/songkick/venues/gigography", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["songkick-artist", "songkick-artist-calendar", "songkick-artist-gigography", "songkick-artist-media", "songkick-event", "songkick-festival", "songkick-festivals", "songkick-filters", "songkick-genre-guide", "songkick-leaderboard", "songkick-livestreams", "songkick-media", "songkick-metro-calendar", "songkick-metros", "songkick-search", "songkick-similar-concerts", "songkick-sitemap", "songkick-sitemap-file", "songkick-suggestions", "songkick-venue", "songkick-venue-calendar", "songkick-venue-gigography"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-songkick-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('artist_calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-artist-calendar', params, response_type: response_type)
      end
      define_method('artist_gigography') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-artist-gigography', params, response_type: response_type)
      end
      define_method('leaderboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-leaderboard', params, response_type: response_type)
      end
      define_method('artist_media') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-artist-media', params, response_type: response_type)
      end
      define_method('artist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-artist', params, response_type: response_type)
      end
      define_method('similar_concerts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-similar-concerts', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-event', params, response_type: response_type)
      end
      define_method('festivals') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-festivals', params, response_type: response_type)
      end
      define_method('festival') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-festival', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-filters', params, response_type: response_type)
      end
      define_method('genre_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-genre-guide', params, response_type: response_type)
      end
      define_method('livestreams') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-livestreams', params, response_type: response_type)
      end
      define_method('media') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-media', params, response_type: response_type)
      end
      define_method('metros') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-metros', params, response_type: response_type)
      end
      define_method('metro_calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-metro-calendar', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-search', params, response_type: response_type)
      end
      define_method('sitemap') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-sitemap', params, response_type: response_type)
      end
      define_method('sitemap_file') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-sitemap-file', params, response_type: response_type)
      end
      define_method('suggestions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-suggestions', params, response_type: response_type)
      end
      define_method('venue_calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-venue-calendar', params, response_type: response_type)
      end
      define_method('venue_gigography') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-venue-gigography', params, response_type: response_type)
      end
      define_method('venue') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('songkick-venue', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
