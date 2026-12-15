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

export class FlightAwareClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  aircraftFlights(params: OperationParamsMap["flightaware-aircraft-flights"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  aircraftTypes(params?: OperationParamsMap["flightaware-aircraft-types"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airlines(params?: OperationParamsMap["flightaware-airlines"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airport(params: OperationParamsMap["flightaware-airport"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airportDirectory(params: OperationParamsMap["flightaware-airport-directory"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airportInfo(params: OperationParamsMap["flightaware-airport-info"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airportStats(params: OperationParamsMap["flightaware-airport-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cancellations(params: OperationParamsMap["flightaware-cancellations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  delays(params?: OperationParamsMap["flightaware-delays"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  findflight(params: OperationParamsMap["flightaware-findflight"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  firBoundaries(params: OperationParamsMap["flightaware-fir-boundaries"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fleet(params: OperationParamsMap["flightaware-fleet"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flight(params: OperationParamsMap["flightaware-flight"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ifrRoutes(params: OperationParamsMap["flightaware-ifr-routes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  liveFlights(params?: OperationParamsMap["flightaware-live-flights"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  registration(params: OperationParamsMap["flightaware-registration"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["flightaware-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sigmets(params?: OperationParamsMap["flightaware-sigmets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tfrs(params?: OperationParamsMap["flightaware-tfrs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  vicinityAirports(params: OperationParamsMap["flightaware-vicinity-airports"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  aircraftFlights(params: OperationParamsMap["flightaware-aircraft-flights"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  aircraftTypes(params?: OperationParamsMap["flightaware-aircraft-types"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airlines(params?: OperationParamsMap["flightaware-airlines"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airport(params: OperationParamsMap["flightaware-airport"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airportDirectory(params: OperationParamsMap["flightaware-airport-directory"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airportInfo(params: OperationParamsMap["flightaware-airport-info"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airportStats(params: OperationParamsMap["flightaware-airport-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cancellations(params: OperationParamsMap["flightaware-cancellations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  delays(params?: OperationParamsMap["flightaware-delays"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  findflight(params: OperationParamsMap["flightaware-findflight"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  firBoundaries(params: OperationParamsMap["flightaware-fir-boundaries"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fleet(params: OperationParamsMap["flightaware-fleet"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flight(params: OperationParamsMap["flightaware-flight"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ifrRoutes(params: OperationParamsMap["flightaware-ifr-routes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  liveFlights(params?: OperationParamsMap["flightaware-live-flights"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  registration(params: OperationParamsMap["flightaware-registration"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["flightaware-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sigmets(params?: OperationParamsMap["flightaware-sigmets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tfrs(params?: OperationParamsMap["flightaware-tfrs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  vicinityAirports(params: OperationParamsMap["flightaware-vicinity-airports"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  aircraftFlights(...args: OperationRequestArgs<"flightaware-aircraft-flights">): Promise<OperationResponseMap["flightaware-aircraft-flights"]>;
  aircraftTypes(...args: OperationRequestArgs<"flightaware-aircraft-types">): Promise<OperationResponseMap["flightaware-aircraft-types"]>;
  airlines(...args: OperationRequestArgs<"flightaware-airlines">): Promise<OperationResponseMap["flightaware-airlines"]>;
  airport(...args: OperationRequestArgs<"flightaware-airport">): Promise<OperationResponseMap["flightaware-airport"]>;
  airportDirectory(...args: OperationRequestArgs<"flightaware-airport-directory">): Promise<OperationResponseMap["flightaware-airport-directory"]>;
  airportInfo(...args: OperationRequestArgs<"flightaware-airport-info">): Promise<OperationResponseMap["flightaware-airport-info"]>;
  airportStats(...args: OperationRequestArgs<"flightaware-airport-stats">): Promise<OperationResponseMap["flightaware-airport-stats"]>;
  cancellations(...args: OperationRequestArgs<"flightaware-cancellations">): Promise<OperationResponseMap["flightaware-cancellations"]>;
  delays(...args: OperationRequestArgs<"flightaware-delays">): Promise<OperationResponseMap["flightaware-delays"]>;
  findflight(...args: OperationRequestArgs<"flightaware-findflight">): Promise<OperationResponseMap["flightaware-findflight"]>;
  firBoundaries(...args: OperationRequestArgs<"flightaware-fir-boundaries">): Promise<OperationResponseMap["flightaware-fir-boundaries"]>;
  fleet(...args: OperationRequestArgs<"flightaware-fleet">): Promise<OperationResponseMap["flightaware-fleet"]>;
  flight(...args: OperationRequestArgs<"flightaware-flight">): Promise<OperationResponseMap["flightaware-flight"]>;
  ifrRoutes(...args: OperationRequestArgs<"flightaware-ifr-routes">): Promise<OperationResponseMap["flightaware-ifr-routes"]>;
  liveFlights(...args: OperationRequestArgs<"flightaware-live-flights">): Promise<OperationResponseMap["flightaware-live-flights"]>;
  registration(...args: OperationRequestArgs<"flightaware-registration">): Promise<OperationResponseMap["flightaware-registration"]>;
  search(...args: OperationRequestArgs<"flightaware-search">): Promise<OperationResponseMap["flightaware-search"]>;
  sigmets(...args: OperationRequestArgs<"flightaware-sigmets">): Promise<OperationResponseMap["flightaware-sigmets"]>;
  tfrs(...args: OperationRequestArgs<"flightaware-tfrs">): Promise<OperationResponseMap["flightaware-tfrs"]>;
  vicinityAirports(...args: OperationRequestArgs<"flightaware-vicinity-airports">): Promise<OperationResponseMap["flightaware-vicinity-airports"]>;
}
export { FlightAwareClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default FlightAwareClient;
