require "json"
require "net/http"
require "uri"

module Crawlora
  module Flightaware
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
      {"flightaware-aircraft-flights": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-aircraft-flights", "method": "GET", "params": [{"description": "Aircraft type id such as B738 (2 to 5 letters or digits) or a three-character prefix with a trailing * such as B73* (case-insensitive).", "in": "query", "name": "aircraft_type", "required": true, "type": "string", "x-example": "B738"}, {"description": "Index of the first row; the page shows 20 rows (default 0). Offsets past the end answer an empty list.", "in": "query", "name": "offset", "type": "string", "x-example": "20"}, {"description": "Sort column; the site's own default is ident.", "enum": ["ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_ete"], "in": "query", "name": "order", "type": "string", "x-example": "filed_ete"}, {"description": "Sort direction; the site treats ASC as ascending and anything else as descending.", "enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string", "x-example": "ASC"}], "path": "/flightaware/aircraft-flights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "aircraft_type", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "string"}, {"enum": ["ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_ete"], "in": "query", "name": "order", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-aircraft-types": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-aircraft-types", "method": "GET", "params": [{"description": "Which list; default catalog.", "enum": ["catalog", "airborne"], "in": "query", "name": "view", "type": "string", "x-example": "catalog"}], "path": "/flightaware/aircraft-types", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["catalog", "airborne"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-airlines": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airlines", "method": "GET", "params": [], "path": "/flightaware/airlines", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightaware-airport": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airport", "method": "GET", "params": [{"description": "Airport IATA or ICAO code such as SFO or KSFO (3 or 4 letters or digits, case-insensitive).", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "KSFO"}], "path": "/flightaware/airport", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-airport-directory": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airport-directory", "method": "GET", "params": [{"description": "US state or territory code such as CA, TX, PR or GU (the 57 codes the site lists, case-insensitive).", "enum": ["AK", "AL", "AR", "AS", "AZ", "CA", "CO", "CQ", "CT", "DC", "DE", "FL", "GA", "GU", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN", "MO", "MQ", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "PR", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VI", "VT", "WA", "WI", "WV", "WY"], "in": "query", "name": "state", "required": true, "type": "string", "x-example": "WY"}], "path": "/flightaware/airport-directory", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["AK", "AL", "AR", "AS", "AZ", "CA", "CO", "CQ", "CT", "DC", "DE", "FL", "GA", "GU", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN", "MO", "MQ", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "PR", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VI", "VT", "WA", "WI", "WV", "WY"], "in": "query", "name": "state", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-airport-info": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airport-info", "method": "GET", "params": [{"description": "Airport IATA or ICAO code such as SFO or KSFO (3 or 4 letters or digits, case-insensitive).", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "KSFO"}, {"description": "Which page; default overview.", "enum": ["overview", "weather", "remarks", "procedures"], "in": "query", "name": "section", "type": "string", "x-example": "weather"}], "path": "/flightaware/airport-info", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["overview", "weather", "remarks", "procedures"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-airport-stats": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airport-stats", "method": "GET", "params": [{"description": "Airport ICAO code such as KSFO or KJFK (3 or 4 letters or digits, case-insensitive).", "in": "query", "name": "airport", "required": true, "type": "string", "x-example": "KSFO"}], "path": "/flightaware/airport-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "airport", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-cancellations": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-cancellations", "method": "GET", "params": [{"description": "Which board to read.", "enum": ["airline", "origin", "destination", "totals"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "airline"}, {"description": "Day; default today.", "enum": ["minus3days", "minus2days", "yesterday", "today", "tomorrow", "plus2days"], "in": "query", "name": "period", "type": "string", "x-example": "today"}, {"description": "Optional airport filter: ICAO code such as KSFO (3 or 4 letters or digits).", "in": "query", "name": "airport", "type": "string", "x-example": "KSFO"}], "path": "/flightaware/cancellations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["airline", "origin", "destination", "totals"], "in": "query", "name": "type", "required": true, "type": "string"}, {"enum": ["minus3days", "minus2days", "yesterday", "today", "tomorrow", "plus2days"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "airport", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-delays": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-delays", "method": "GET", "params": [{"description": "Which feed to read; default map.", "enum": ["map", "list"], "in": "query", "name": "view", "type": "string", "x-example": "list"}], "path": "/flightaware/delays", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["map", "list"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-findflight": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-findflight", "method": "GET", "params": [{"description": "Origin: IATA or ICAO airport code, terminal-area code (ZNY, ZOA) or city name, 2 to 40 characters.", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "KSFO"}, {"description": "Destination: IATA or ICAO airport code, terminal-area code or city name, 2 to 40 characters.", "in": "query", "name": "destination", "required": true, "type": "string", "x-example": "KJFK"}], "path": "/flightaware/findflight", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-fir-boundaries": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-fir-boundaries", "method": "GET", "params": [{"description": "FIR code of 4 letters or digits such as KZNY (case-insensitive).", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "KZNY"}], "path": "/flightaware/fir-boundaries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-fleet": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-fleet", "method": "GET", "params": [{"description": "Airline ICAO code of 3 letters or digits such as UAL, DAL or AAL (case-insensitive).", "in": "query", "name": "airline", "required": true, "type": "string", "x-example": "UAL"}, {"description": "Which board; default airborne.", "enum": ["airborne", "cancelled"], "in": "query", "name": "view", "type": "string", "x-example": "airborne"}, {"description": "Index of the first row; the page shows 20 rows (default 0). Offsets past the end answer an empty list.", "in": "query", "name": "offset", "type": "string", "x-example": "20"}, {"description": "Sort column; the site's own default is ident. actualdeparturetime and estimatedarrivaltime exist only for view airborne, filed_departuretime only for view cancelled.", "enum": ["ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_departuretime"], "in": "query", "name": "order", "type": "string", "x-example": "ident"}, {"description": "Sort direction; the site treats ASC as ascending and anything else as descending.", "enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string", "x-example": "ASC"}], "path": "/flightaware/fleet", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "airline", "required": true, "type": "string"}, {"enum": ["airborne", "cancelled"], "in": "query", "name": "view", "type": "string"}, {"in": "query", "name": "offset", "type": "string"}, {"enum": ["ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_departuretime"], "in": "query", "name": "order", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-flight": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-flight", "method": "GET", "params": [{"description": "Flight identifier such as UAL1, UA1, a callsign or an aircraft registration (2 to 12 letters and digits).", "in": "query", "name": "ident", "required": true, "type": "string", "x-example": "UAL1"}], "path": "/flightaware/flight", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ident", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-ifr-routes": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-ifr-routes", "method": "GET", "params": [{"description": "Origin airport IATA or ICAO code such as SFO or KSFO (3 or 4 letters or digits).", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "KSFO"}, {"description": "Destination airport IATA or ICAO code such as JFK or KJFK (3 or 4 letters or digits).", "in": "query", "name": "destination", "required": true, "type": "string", "x-example": "KJFK"}], "path": "/flightaware/ifr-routes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-live-flights": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-live-flights", "method": "GET", "params": [{"description": "Aircraft type id from flightaware_aircraft_types, for example B738 (2 to 5 letters or digits), or a three-character prefix with a trailing * such as B73* for every type starting with it.", "in": "query", "name": "aircraft_type", "type": "string", "x-example": "B738"}, {"description": "Airline ICAO code such as UAL.", "in": "query", "name": "airline", "type": "string"}, {"description": "Airport code such as KSFO.", "in": "query", "name": "airport", "type": "string"}, {"default": "true", "description": "Set false to omit each flight's track array; default true.", "enum": ["true", "false"], "in": "query", "name": "include_track", "type": "string"}], "path": "/flightaware/live-flights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "aircraft_type", "type": "string"}, {"in": "query", "name": "airline", "type": "string"}, {"in": "query", "name": "airport", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "include_track", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-registration": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-registration", "method": "GET", "params": [{"description": "US tail number such as N172SP without a hyphen (2 to 10 letters or digits, case-insensitive).", "in": "query", "name": "tail", "required": true, "type": "string", "x-example": "N172SP"}], "path": "/flightaware/registration", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tail", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-search": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-search", "method": "GET", "params": [{"description": "Which suggestion list to search.", "enum": ["flight", "airport", "registration", "airline", "fir"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "airport"}, {"description": "Search term of 1 to 60 letters, digits, spaces and . ' / _ - (Unicode letters allowed).", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "san francisco"}], "path": "/flightaware/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["flight", "airport", "registration", "airline", "fir"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-sigmets": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-sigmets", "method": "GET", "params": [{"description": "Which advisories; default all.", "enum": ["all", "SIGMET", "AIRMET"], "in": "query", "name": "type", "type": "string", "x-example": "AIRMET"}], "path": "/flightaware/sigmets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["all", "SIGMET", "AIRMET"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-tfrs": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-tfrs", "method": "GET", "params": [], "path": "/flightaware/tfrs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightaware-vicinity-airports": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-vicinity-airports", "method": "GET", "params": [{"description": "Western longitude, -180 to 180.", "in": "query", "name": "min_lon", "required": true, "type": "string", "x-example": "-123"}, {"description": "Southern latitude, -90 to 90.", "in": "query", "name": "min_lat", "required": true, "type": "string", "x-example": "37"}, {"description": "Eastern longitude, -180 to 180, greater than min_lon.", "in": "query", "name": "max_lon", "required": true, "type": "string", "x-example": "-121"}, {"description": "Northern latitude, -90 to 90, greater than min_lat.", "in": "query", "name": "max_lat", "required": true, "type": "string", "x-example": "38"}], "path": "/flightaware/vicinity-airports", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "min_lon", "required": true, "type": "string"}, {"in": "query", "name": "min_lat", "required": true, "type": "string"}, {"in": "query", "name": "max_lon", "required": true, "type": "string"}, {"in": "query", "name": "max_lat", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["flightaware-aircraft-flights", "flightaware-aircraft-types", "flightaware-airlines", "flightaware-airport", "flightaware-airport-directory", "flightaware-airport-info", "flightaware-airport-stats", "flightaware-cancellations", "flightaware-delays", "flightaware-findflight", "flightaware-fir-boundaries", "flightaware-fleet", "flightaware-flight", "flightaware-ifr-routes", "flightaware-live-flights", "flightaware-registration", "flightaware-search", "flightaware-sigmets", "flightaware-tfrs", "flightaware-vicinity-airports"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-flightaware-ruby/0.1.0", transport: nil)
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

            define_method('aircraft_flights') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-aircraft-flights', params, response_type: response_type)
      end
      define_method('aircraft_types') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-aircraft-types', params, response_type: response_type)
      end
      define_method('airlines') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-airlines', params, response_type: response_type)
      end
      define_method('airport') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-airport', params, response_type: response_type)
      end
      define_method('airport_directory') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-airport-directory', params, response_type: response_type)
      end
      define_method('airport_info') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-airport-info', params, response_type: response_type)
      end
      define_method('airport_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-airport-stats', params, response_type: response_type)
      end
      define_method('cancellations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-cancellations', params, response_type: response_type)
      end
      define_method('delays') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-delays', params, response_type: response_type)
      end
      define_method('findflight') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-findflight', params, response_type: response_type)
      end
      define_method('fir_boundaries') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-fir-boundaries', params, response_type: response_type)
      end
      define_method('fleet') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-fleet', params, response_type: response_type)
      end
      define_method('flight') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-flight', params, response_type: response_type)
      end
      define_method('ifr_routes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-ifr-routes', params, response_type: response_type)
      end
      define_method('live_flights') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-live-flights', params, response_type: response_type)
      end
      define_method('registration') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-registration', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-search', params, response_type: response_type)
      end
      define_method('sigmets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-sigmets', params, response_type: response_type)
      end
      define_method('tfrs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-tfrs', params, response_type: response_type)
      end
      define_method('vicinity_airports') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightaware-vicinity-airports', params, response_type: response_type)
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
