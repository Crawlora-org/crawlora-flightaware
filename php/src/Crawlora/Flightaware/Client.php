<?php

declare(strict_types=1);

namespace Crawlora\Flightaware;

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

    public const PLATFORM = 'flightaware';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 20;
    public const OPERATION_IDS = ["flightaware-aircraft-flights", "flightaware-aircraft-types", "flightaware-airlines", "flightaware-airport", "flightaware-airport-directory", "flightaware-airport-info", "flightaware-airport-stats", "flightaware-cancellations", "flightaware-delays", "flightaware-findflight", "flightaware-fir-boundaries", "flightaware-fleet", "flightaware-flight", "flightaware-ifr-routes", "flightaware-live-flights", "flightaware-registration", "flightaware-search", "flightaware-sigmets", "flightaware-tfrs", "flightaware-vicinity-airports"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"flightaware-aircraft-flights": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-aircraft-flights", "method": "GET", "params": [{"description": "Aircraft type id such as B738 (2 to 5 letters or digits) or a three-character prefix with a trailing * such as B73* (case-insensitive).", "in": "query", "name": "aircraft_type", "required": true, "type": "string", "x-example": "B738"}, {"description": "Index of the first row; the page shows 20 rows (default 0). Offsets past the end answer an empty list.", "in": "query", "name": "offset", "type": "string", "x-example": "20"}, {"description": "Sort column; the site's own default is ident.", "enum": ["ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_ete"], "in": "query", "name": "order", "type": "string", "x-example": "filed_ete"}, {"description": "Sort direction; the site treats ASC as ascending and anything else as descending.", "enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string", "x-example": "ASC"}], "path": "/flightaware/aircraft-flights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "aircraft_type", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "string"}, {"enum": ["ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_ete"], "in": "query", "name": "order", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-aircraft-types": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-aircraft-types", "method": "GET", "params": [{"description": "Which list; default catalog.", "enum": ["catalog", "airborne"], "in": "query", "name": "view", "type": "string", "x-example": "catalog"}], "path": "/flightaware/aircraft-types", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["catalog", "airborne"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-airlines": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airlines", "method": "GET", "params": [], "path": "/flightaware/airlines", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightaware-airport": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airport", "method": "GET", "params": [{"description": "Airport IATA or ICAO code such as SFO or KSFO (3 or 4 letters or digits, case-insensitive).", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "KSFO"}], "path": "/flightaware/airport", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-airport-directory": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airport-directory", "method": "GET", "params": [{"description": "US state or territory code such as CA, TX, PR or GU (the 57 codes the site lists, case-insensitive).", "enum": ["AK", "AL", "AR", "AS", "AZ", "CA", "CO", "CQ", "CT", "DC", "DE", "FL", "GA", "GU", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN", "MO", "MQ", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "PR", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VI", "VT", "WA", "WI", "WV", "WY"], "in": "query", "name": "state", "required": true, "type": "string", "x-example": "WY"}], "path": "/flightaware/airport-directory", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["AK", "AL", "AR", "AS", "AZ", "CA", "CO", "CQ", "CT", "DC", "DE", "FL", "GA", "GU", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN", "MO", "MQ", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "PR", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VI", "VT", "WA", "WI", "WV", "WY"], "in": "query", "name": "state", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-airport-info": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airport-info", "method": "GET", "params": [{"description": "Airport IATA or ICAO code such as SFO or KSFO (3 or 4 letters or digits, case-insensitive).", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "KSFO"}, {"description": "Which page; default overview.", "enum": ["overview", "weather", "remarks", "procedures"], "in": "query", "name": "section", "type": "string", "x-example": "weather"}], "path": "/flightaware/airport-info", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["overview", "weather", "remarks", "procedures"], "in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-airport-stats": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-airport-stats", "method": "GET", "params": [{"description": "Airport ICAO code such as KSFO or KJFK (3 or 4 letters or digits, case-insensitive).", "in": "query", "name": "airport", "required": true, "type": "string", "x-example": "KSFO"}], "path": "/flightaware/airport-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "airport", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-cancellations": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-cancellations", "method": "GET", "params": [{"description": "Which board to read.", "enum": ["airline", "origin", "destination", "totals"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "airline"}, {"description": "Day; default today.", "enum": ["minus3days", "minus2days", "yesterday", "today", "tomorrow", "plus2days"], "in": "query", "name": "period", "type": "string", "x-example": "today"}, {"description": "Optional airport filter: ICAO code such as KSFO (3 or 4 letters or digits).", "in": "query", "name": "airport", "type": "string", "x-example": "KSFO"}], "path": "/flightaware/cancellations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["airline", "origin", "destination", "totals"], "in": "query", "name": "type", "required": true, "type": "string"}, {"enum": ["minus3days", "minus2days", "yesterday", "today", "tomorrow", "plus2days"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "airport", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-delays": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-delays", "method": "GET", "params": [{"description": "Which feed to read; default map.", "enum": ["map", "list"], "in": "query", "name": "view", "type": "string", "x-example": "list"}], "path": "/flightaware/delays", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["map", "list"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-findflight": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-findflight", "method": "GET", "params": [{"description": "Origin: IATA or ICAO airport code, terminal-area code (ZNY, ZOA) or city name, 2 to 40 characters.", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "KSFO"}, {"description": "Destination: IATA or ICAO airport code, terminal-area code or city name, 2 to 40 characters.", "in": "query", "name": "destination", "required": true, "type": "string", "x-example": "KJFK"}], "path": "/flightaware/findflight", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-fir-boundaries": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-fir-boundaries", "method": "GET", "params": [{"description": "FIR code of 4 letters or digits such as KZNY (case-insensitive).", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "KZNY"}], "path": "/flightaware/fir-boundaries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-fleet": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-fleet", "method": "GET", "params": [{"description": "Airline ICAO code of 3 letters or digits such as UAL, DAL or AAL (case-insensitive).", "in": "query", "name": "airline", "required": true, "type": "string", "x-example": "UAL"}, {"description": "Which board; default airborne.", "enum": ["airborne", "cancelled"], "in": "query", "name": "view", "type": "string", "x-example": "airborne"}, {"description": "Index of the first row; the page shows 20 rows (default 0). Offsets past the end answer an empty list.", "in": "query", "name": "offset", "type": "string", "x-example": "20"}, {"description": "Sort column; the site's own default is ident. actualdeparturetime and estimatedarrivaltime exist only for view airborne, filed_departuretime only for view cancelled.", "enum": ["ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_departuretime"], "in": "query", "name": "order", "type": "string", "x-example": "ident"}, {"description": "Sort direction; the site treats ASC as ascending and anything else as descending.", "enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string", "x-example": "ASC"}], "path": "/flightaware/fleet", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "airline", "required": true, "type": "string"}, {"enum": ["airborne", "cancelled"], "in": "query", "name": "view", "type": "string"}, {"in": "query", "name": "offset", "type": "string"}, {"enum": ["ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_departuretime"], "in": "query", "name": "order", "type": "string"}, {"enum": ["ASC", "DESC"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-flight": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-flight", "method": "GET", "params": [{"description": "Flight identifier such as UAL1, UA1, a callsign or an aircraft registration (2 to 12 letters and digits).", "in": "query", "name": "ident", "required": true, "type": "string", "x-example": "UAL1"}], "path": "/flightaware/flight", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ident", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-ifr-routes": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-ifr-routes", "method": "GET", "params": [{"description": "Origin airport IATA or ICAO code such as SFO or KSFO (3 or 4 letters or digits).", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "KSFO"}, {"description": "Destination airport IATA or ICAO code such as JFK or KJFK (3 or 4 letters or digits).", "in": "query", "name": "destination", "required": true, "type": "string", "x-example": "KJFK"}], "path": "/flightaware/ifr-routes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-live-flights": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-live-flights", "method": "GET", "params": [{"description": "Aircraft type id from flightaware_aircraft_types, for example B738 (2 to 5 letters or digits), or a three-character prefix with a trailing * such as B73* for every type starting with it.", "in": "query", "name": "aircraft_type", "type": "string", "x-example": "B738"}, {"description": "Airline ICAO code such as UAL.", "in": "query", "name": "airline", "type": "string"}, {"description": "Airport code such as KSFO.", "in": "query", "name": "airport", "type": "string"}, {"default": "true", "description": "Set false to omit each flight's track array; default true.", "enum": ["true", "false"], "in": "query", "name": "include_track", "type": "string"}], "path": "/flightaware/live-flights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "aircraft_type", "type": "string"}, {"in": "query", "name": "airline", "type": "string"}, {"in": "query", "name": "airport", "type": "string"}, {"enum": ["true", "false"], "in": "query", "name": "include_track", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-registration": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-registration", "method": "GET", "params": [{"description": "US tail number such as N172SP without a hyphen (2 to 10 letters or digits, case-insensitive).", "in": "query", "name": "tail", "required": true, "type": "string", "x-example": "N172SP"}], "path": "/flightaware/registration", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tail", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-search": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-search", "method": "GET", "params": [{"description": "Which suggestion list to search.", "enum": ["flight", "airport", "registration", "airline", "fir"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "airport"}, {"description": "Search term of 1 to 60 letters, digits, spaces and . ' / _ - (Unicode letters allowed).", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "san francisco"}], "path": "/flightaware/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["flight", "airport", "registration", "airline", "fir"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-sigmets": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-sigmets", "method": "GET", "params": [{"description": "Which advisories; default all.", "enum": ["all", "SIGMET", "AIRMET"], "in": "query", "name": "type", "type": "string", "x-example": "AIRMET"}], "path": "/flightaware/sigmets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["all", "SIGMET", "AIRMET"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightaware-tfrs": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-tfrs", "method": "GET", "params": [], "path": "/flightaware/tfrs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightaware-vicinity-airports": {"bodyParam": null, "bodyRequired": false, "id": "flightaware-vicinity-airports", "method": "GET", "params": [{"description": "Western longitude, -180 to 180.", "in": "query", "name": "min_lon", "required": true, "type": "string", "x-example": "-123"}, {"description": "Southern latitude, -90 to 90.", "in": "query", "name": "min_lat", "required": true, "type": "string", "x-example": "37"}, {"description": "Eastern longitude, -180 to 180, greater than min_lon.", "in": "query", "name": "max_lon", "required": true, "type": "string", "x-example": "-121"}, {"description": "Northern latitude, -90 to 90, greater than min_lat.", "in": "query", "name": "max_lat", "required": true, "type": "string", "x-example": "38"}], "path": "/flightaware/vicinity-airports", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "min_lon", "required": true, "type": "string"}, {"in": "query", "name": "min_lat", "required": true, "type": "string"}, {"in": "query", "name": "max_lon", "required": true, "type": "string"}, {"in": "query", "name": "max_lat", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-flightaware-php/0.1.0',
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

    public function aircraft_flights(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-aircraft-flights", $params, $responseType);
    }
    public function aircraft_types(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-aircraft-types", $params, $responseType);
    }
    public function airlines(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-airlines", $params, $responseType);
    }
    public function airport(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-airport", $params, $responseType);
    }
    public function airport_directory(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-airport-directory", $params, $responseType);
    }
    public function airport_info(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-airport-info", $params, $responseType);
    }
    public function airport_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-airport-stats", $params, $responseType);
    }
    public function cancellations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-cancellations", $params, $responseType);
    }
    public function delays(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-delays", $params, $responseType);
    }
    public function findflight(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-findflight", $params, $responseType);
    }
    public function fir_boundaries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-fir-boundaries", $params, $responseType);
    }
    public function fleet(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-fleet", $params, $responseType);
    }
    public function flight(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-flight", $params, $responseType);
    }
    public function ifr_routes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-ifr-routes", $params, $responseType);
    }
    public function live_flights(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-live-flights", $params, $responseType);
    }
    public function registration(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-registration", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-search", $params, $responseType);
    }
    public function sigmets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-sigmets", $params, $responseType);
    }
    public function tfrs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-tfrs", $params, $responseType);
    }
    public function vicinity_airports(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightaware-vicinity-airports", $params, $responseType);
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
