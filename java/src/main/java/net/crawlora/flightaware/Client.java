package net.crawlora.flightaware;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the FlightAware endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 20;
    public static final List<String> OPERATION_IDS = List.of(
            "flightaware-aircraft-flights",
            "flightaware-aircraft-types",
            "flightaware-airlines",
            "flightaware-airport",
            "flightaware-airport-directory",
            "flightaware-airport-info",
            "flightaware-airport-stats",
            "flightaware-cancellations",
            "flightaware-delays",
            "flightaware-findflight",
            "flightaware-fir-boundaries",
            "flightaware-fleet",
            "flightaware-flight",
            "flightaware-ifr-routes",
            "flightaware-live-flights",
            "flightaware-registration",
            "flightaware-search",
            "flightaware-sigmets",
            "flightaware-tfrs",
            "flightaware-vicinity-airports"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("flightaware-aircraft-flights", new Operation("flightaware-aircraft-flights", "GET", "/flightaware/aircraft-flights", Map.ofEntries(Map.entry("aircraft_type", new Param("aircraft_type", "query", true, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "string", List.of(), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_ete"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("ASC", "DESC"), "csv"))), List.of("application/json")));
        operations.put("flightaware-aircraft-types", new Operation("flightaware-aircraft-types", "GET", "/flightaware/aircraft-types", Map.ofEntries(Map.entry("view", new Param("view", "query", false, "string", List.of("catalog", "airborne"), "csv"))), List.of("application/json")));
        operations.put("flightaware-airlines", new Operation("flightaware-airlines", "GET", "/flightaware/airlines", Map.of(), List.of("application/json")));
        operations.put("flightaware-airport", new Operation("flightaware-airport", "GET", "/flightaware/airport", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-airport-directory", new Operation("flightaware-airport-directory", "GET", "/flightaware/airport-directory", Map.ofEntries(Map.entry("state", new Param("state", "query", true, "string", List.of("AK", "AL", "AR", "AS", "AZ", "CA", "CO", "CQ", "CT", "DC", "DE", "FL", "GA", "GU", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN", "MO", "MQ", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "PR", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VI", "VT", "WA", "WI", "WV", "WY"), "csv"))), List.of("application/json")));
        operations.put("flightaware-airport-info", new Operation("flightaware-airport-info", "GET", "/flightaware/airport-info", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv")), Map.entry("section", new Param("section", "query", false, "string", List.of("overview", "weather", "remarks", "procedures"), "csv"))), List.of("application/json")));
        operations.put("flightaware-airport-stats", new Operation("flightaware-airport-stats", "GET", "/flightaware/airport-stats", Map.ofEntries(Map.entry("airport", new Param("airport", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-cancellations", new Operation("flightaware-cancellations", "GET", "/flightaware/cancellations", Map.ofEntries(Map.entry("type", new Param("type", "query", true, "string", List.of("airline", "origin", "destination", "totals"), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("minus3days", "minus2days", "yesterday", "today", "tomorrow", "plus2days"), "csv")), Map.entry("airport", new Param("airport", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-delays", new Operation("flightaware-delays", "GET", "/flightaware/delays", Map.ofEntries(Map.entry("view", new Param("view", "query", false, "string", List.of("map", "list"), "csv"))), List.of("application/json")));
        operations.put("flightaware-findflight", new Operation("flightaware-findflight", "GET", "/flightaware/findflight", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-fir-boundaries", new Operation("flightaware-fir-boundaries", "GET", "/flightaware/fir-boundaries", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-fleet", new Operation("flightaware-fleet", "GET", "/flightaware/fleet", Map.ofEntries(Map.entry("airline", new Param("airline", "query", true, "string", List.of(), "csv")), Map.entry("view", new Param("view", "query", false, "string", List.of("airborne", "cancelled"), "csv")), Map.entry("offset", new Param("offset", "query", false, "string", List.of(), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("ident", "aircrafttype", "origin", "destination", "actualdeparturetime", "estimatedarrivaltime", "filed_departuretime"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("ASC", "DESC"), "csv"))), List.of("application/json")));
        operations.put("flightaware-flight", new Operation("flightaware-flight", "GET", "/flightaware/flight", Map.ofEntries(Map.entry("ident", new Param("ident", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-ifr-routes", new Operation("flightaware-ifr-routes", "GET", "/flightaware/ifr-routes", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-live-flights", new Operation("flightaware-live-flights", "GET", "/flightaware/live-flights", Map.ofEntries(Map.entry("aircraft_type", new Param("aircraft_type", "query", false, "string", List.of(), "csv")), Map.entry("airline", new Param("airline", "query", false, "string", List.of(), "csv")), Map.entry("airport", new Param("airport", "query", false, "string", List.of(), "csv")), Map.entry("include_track", new Param("include_track", "query", false, "string", List.of("true", "false"), "csv"))), List.of("application/json")));
        operations.put("flightaware-registration", new Operation("flightaware-registration", "GET", "/flightaware/registration", Map.ofEntries(Map.entry("tail", new Param("tail", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-search", new Operation("flightaware-search", "GET", "/flightaware/search", Map.ofEntries(Map.entry("kind", new Param("kind", "query", true, "string", List.of("flight", "airport", "registration", "airline", "fir"), "csv")), Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightaware-sigmets", new Operation("flightaware-sigmets", "GET", "/flightaware/sigmets", Map.ofEntries(Map.entry("type", new Param("type", "query", false, "string", List.of("all", "SIGMET", "AIRMET"), "csv"))), List.of("application/json")));
        operations.put("flightaware-tfrs", new Operation("flightaware-tfrs", "GET", "/flightaware/tfrs", Map.of(), List.of("application/json")));
        operations.put("flightaware-vicinity-airports", new Operation("flightaware-vicinity-airports", "GET", "/flightaware/vicinity-airports", Map.ofEntries(Map.entry("min_lon", new Param("min_lon", "query", true, "string", List.of(), "csv")), Map.entry("min_lat", new Param("min_lat", "query", true, "string", List.of(), "csv")), Map.entry("max_lon", new Param("max_lon", "query", true, "string", List.of(), "csv")), Map.entry("max_lat", new Param("max_lat", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown FlightAware operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object aircraftFlights(Map<String, ?> params) { return request("flightaware-aircraft-flights", params); }
    public Object aircraftTypes(Map<String, ?> params) { return request("flightaware-aircraft-types", params); }
    public Object airlines(Map<String, ?> params) { return request("flightaware-airlines", params); }
    public Object airport(Map<String, ?> params) { return request("flightaware-airport", params); }
    public Object airportDirectory(Map<String, ?> params) { return request("flightaware-airport-directory", params); }
    public Object airportInfo(Map<String, ?> params) { return request("flightaware-airport-info", params); }
    public Object airportStats(Map<String, ?> params) { return request("flightaware-airport-stats", params); }
    public Object cancellations(Map<String, ?> params) { return request("flightaware-cancellations", params); }
    public Object delays(Map<String, ?> params) { return request("flightaware-delays", params); }
    public Object findflight(Map<String, ?> params) { return request("flightaware-findflight", params); }
    public Object firBoundaries(Map<String, ?> params) { return request("flightaware-fir-boundaries", params); }
    public Object fleet(Map<String, ?> params) { return request("flightaware-fleet", params); }
    public Object flight(Map<String, ?> params) { return request("flightaware-flight", params); }
    public Object ifrRoutes(Map<String, ?> params) { return request("flightaware-ifr-routes", params); }
    public Object liveFlights(Map<String, ?> params) { return request("flightaware-live-flights", params); }
    public Object registration(Map<String, ?> params) { return request("flightaware-registration", params); }
    public Object search(Map<String, ?> params) { return request("flightaware-search", params); }
    public Object sigmets(Map<String, ?> params) { return request("flightaware-sigmets", params); }
    public Object tfrs(Map<String, ?> params) { return request("flightaware-tfrs", params); }
    public Object vicinityAirports(Map<String, ?> params) { return request("flightaware-vicinity-airports", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
