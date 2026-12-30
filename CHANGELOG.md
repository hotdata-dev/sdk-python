# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- chore(results): clarify handling of duplicate columns and null values in csv
- feat(spans): add 408 timeout response to ingest endpoints
- Python 3.11 or later is now required; support for Python 3.10, which has reached end of life, is dropped

## [0.16.1] - 2026-12-22

### Fixed

- fix(config): `HOTDATA_API_URL` set the CLI way (ending in `/v1`) no longer sends requests to `/v1/v1/…`; the SDK drops the trailing `/v1`

### Changed

- feat(usage): make storage fields optional with include_storage param

## [0.16.0] - 2026-12-18

### Added

- feat(query): `QueryRequest.params` binds values to `$name` parameters in SQL (and `{name:Type}` in the ClickHouse dialect)
- feat(saved-queries): saved queries declare parameters (`QueryParam`), and `ExecuteSavedQueryRequest.params` supplies their values
- feat(streams): `StreamsApi.update_stream_handler` adds a text index to a column; `StreamColumn` shows `indexed` and `backfilling`
- feat(streams): `StreamResponse.id_index_up_to_date` and `StreamColumnHint.indexed`
- feat(usage): `UsageApi` takes `until` to end the period, and the response includes stream bytes ingested
- feat(license): `LicenseApi.get_license` reports a self-hosted install's license state

### Fixed

- fix(queries): `QueryParam.default` accepts any JSON value; a saved query with a scalar default no longer fails to parse

## [0.15.1] - 2026-11-19

### Fixed

- fix(query): `query_arrow` enforces `max_auto_bytes` when it reads a large result from the Results API, and keeps the response body when a 200 is not Arrow

## [0.15.0] - 2026-11-19

### Added

- feat(query): add `QueryApi.query_arrow`, which returns a query's rows as Arrow in one call, with the rollup outcome and other response-header values

## [0.14.0] - 2026-11-19

### Changed

- feat(streams): add json response content type and spans request schema
- feat(jobs): add rollup job types

## [0.13.0] - 2026-11-06

### Changed

- feat(query): support update statements
- feat(query): support delete statements with where clause
- chore(loads): document table write locking and retry behavior
- feat(tables): add layout property to table schemas
- feat(jobs): add ivf_rebalance_sweep job type
- chore(query): clarify write statement and dialect documentation
- chore: add 503 service unavailable response to load endpoints

## [0.12.0] - 2026-10-15

### Added

- `hotdata.Configuration` reads `HOTDATA_API_KEY`, `HOTDATA_WORKSPACE` and
  `HOTDATA_API_URL` from the environment when `api_key`, `workspace_id` or
  `host` is not passed, matching the CLI. Explicit arguments always win and an
  empty variable counts as unset.
- A workspace-scoped call made with no workspace id configured now raises
  `hotdata.MissingWorkspaceError` (an `ApiValueError`) before anything is sent,
  naming `workspace_id=` and `HOTDATA_WORKSPACE`. Previously the request went
  out without `X-Workspace-Id` and the server answered a bare 404. Calls that
  pass the header via `_headers`, use `_request_auth`, or target endpoints that
  are not workspace-scoped (the Workspaces endpoints) are unaffected.
- `QueryApi.fetch_ready_result(result_id, x_database_id, offset=, limit=,
  format=)` waits for a result to be `ready` and then fetches its rows in one
  call. `QueryApi.wait_for_result` is unchanged: it polls with `limit=0` and
  returns a status-only response with no rows, which its docstring now states
  up front.
- `DatabasesApi.load_database_table` and `ConnectionsApi.load_managed_table`
  (the classes exported from `hotdata`) retry automatically while another load
  holds the table: HTTP 409 with error code `RESOURCE_LOCKED` is retried,
  honouring `Retry-After` (else exponential backoff) with jitter, under a
  60s budget by default. Tune or disable with `LoadRetryPolicy`
  (`DatabasesApi(client, load_retry=LoadRetryPolicy(...))`); when the budget
  runs out, `hotdata.TableLockedError` (a 409 `ApiException`) is raised. Other
  409s (`CONFLICT`, `IDEMPOTENCY_KEY_CONFLICT`) are never retried. The raw
  generated classes stay available under `hotdata.api.*`.

### Changed

- **Breaking:** request models reject unknown fields. Every model used as a
  request body (`QueryRequest`, `LoadManagedTableRequest`,
  `CreateDatabaseRequest`, ... and the models nested in them) now carries
  `extra="forbid"`, so a misspelled keyword, or a field a newer API has that
  this SDK release does not know yet, raises `pydantic.ValidationError` at
  construction instead of being silently dropped from the request. Upgrade the
  SDK to use a new field. Response models are unchanged: unknown fields in
  server responses are still ignored, so a newer server never breaks an older
  SDK.
- feat(query): add arrow ipc stream response format
- chore(query): clarify write statement handling in dialect parameter
- chore(indexes): clarify vector index constraints and algorithms
- chore(indexes): clarify vector precision documentation
- chore: clarify sorted table and index creation constraints
- feat(indexes): add nlist field to index responses
- chore(uploads): clarify finalized upload retention period
- chore(loads): clarify idempotency key conflict behavior
- chore(uploads): clarify finalize token validation errors
- feat(jobs): add ivf_index_hold job type support
- feat(indexes): add algorithm and probe_fraction support
- chore: add 403 forbidden response to endpoints
- feat(jobs): add database_fork job type

### Security

- fix(deps): require urllib3 >=2.8.0 (GHSA-8988-9cw3-xx77, GHSA-gh4c-6fx4-qh6g,
  GHSA-vxq7-64xx-v4gw). Projects that pin urllib3 below 2.8.0 must raise that
  pin to upgrade.

## [0.11.0] - 2026-09-18

### Removed

- **Breaking:** the Secrets, Refresh, and Connection Types endpoints were retired
  from the HotData API and are gone from the SDK: `SecretsApi`, `RefreshApi`,
  `ConnectionTypesApi`, and their request/response models
  (`CreateSecretRequest`, `UpdateSecretRequest`, `RefreshRequest`, etc.).
- **Breaking:** `ConnectionsApi.check_connection_health` and
  `ConnectionHealthResponse` are removed.
- **Breaking:** the `data_refresh_table` / `data_refresh_connection` `JobType`
  values and the corresponding `JobResult` variants
  (`TableRefreshResult` / `ConnectionRefreshResult`) are removed.

### Changed

- chore(databases): clarify fork naming behavior
- docs: adopt "instant database" / "instant catalog" terminology in hand-written
  prose. Documentation only — all public API symbols (`ManagedTableResponse`,
  `load_managed_table`, the `managed` source type, etc.) are unchanged for
  compatibility. Generated docstrings pick up the new wording on the next client
  regeneration from the updated OpenAPI spec.
- feat(query): add dialect parameter to query request
- perf(transport): request compressed responses. urllib3 defaults every
  connection to `Accept-Encoding: identity`, which asks the server *not* to
  compress, so every JSON response came back uncompressed. The client now
  advertises `urllib3.util.request.ACCEPT_ENCODING` — exactly the codecs the
  installed urllib3 can transparently decode. Response bodies are unchanged;
  a caller or operation can still pass an explicit `Accept-Encoding` (matched
  case-insensitively). Arrow IPC fetches opt out and stay uncompressed, since
  their record batches are frequently compressed by the writer already.
- feat(transport): send an SDK `User-Agent`. Requests identified themselves as
  `OpenAPI-Generator/1.0.0/python`; they now send
  `hotdata-python/<version> (Python/<py>; urllib3/<urllib3>)`. Setting
  `ApiClient.user_agent` still overrides it.

## [0.10.0] - 2026-08-18

### Removed

- **Breaking:** the API-token → JWT key exchange is deprecated and removed. The
  client no longer POSTs your token to `/v1/auth/jwt`, caches the minted JWT, or
  refreshes it with a `refresh_token` grant — the API token configured as
  `api_key` is sent verbatim as `Authorization: Bearer <token>`. The internal
  `hotdata._auth` module (and its `TokenExchangeError`) is gone, `api_key` is a
  plain attribute rather than a minting property, and the
  `HOTDATA_DISABLE_JWT_EXCHANGE` escape hatch no longer does anything (it is
  safe to unset). Callers passing an API token need no change; callers that were
  passing a pre-minted JWT can keep doing so, since it is now forwarded as the
  bearer credential like any other token.

## [0.9.1] - 2026-08-18

### Fixed

- fix(auth): take a token's expiry from its own `exp` claim, and retry once on a 401

### Changed

- chore: add request/response examples and update documentation
- feat(loads): add idempotency_key to load requests
- feat(loads): support inline csv data in table load requests
- feat(databases): add bulk operations and count endpoint

## [0.9.0] - 2026-08-11

### Changed

- feat(information-schema): `TableInfo` now reports the table's declared storage
  layout via `partition_by` and `sorted_by`, so a caller can read back the layout
  a table was created with — it is fixed at creation and cannot be altered, so
  reading it is the only way to confirm what was actually applied. Both fields
  are **required**: code that constructs `TableInfo` directly (test mocks,
  fixtures) must now supply them, while code that only reads responses is
  unaffected. Note the existing `feat(tables): add partition_by and sorted_by
  configuration` entry below covers the *write* side — declaring a layout — which
  is a different half of the same feature.
- feat(tables): add partition_by and sorted_by configuration
- chore(query-runs): clarify user_public_id documentation
- feat(databases): add search parameter to list endpoint
- chore(databases): make pagination fields nullable
- feat(databases): add pagination support to list endpoint.
  `DatabasesApi.list_databases` gains `limit` and `cursor`, and the response
  gains `count`, `has_more`, and `next_cursor`. Note the behavior change: a call
  with no `limit` now returns a single page rather than every database, so
  callers that relied on one call seeing everything should follow `next_cursor`
  while `has_more` is true.

### Removed

- **Breaking:** sandbox session scoping is gone. The `SessionId` security scheme
  no longer exists in the Hotdata OpenAPI spec, so `X-Session-Id` is no longer
  sent on `/v1/query` or the results endpoints. `Configuration`'s `session_id`
  keyword argument and property are removed along with it — passing
  `session_id=` now raises `TypeError` instead of silently setting a header
  nothing reads. The server stopped enforcing session scoping before this
  release, so requests behave the same with or without the value; drop it from
  your `Configuration(...)` calls.
- The legacy `POST /v1/files` upload endpoints have been removed in favor of the
  presigned upload flow. This drops `hotdata.UploadsApi.upload_stream`, the raw
  `upload_file(body=...)` / `list_uploads` operations, and the `UploadResponse`,
  `UploadInfo`, and `ListUploadsResponse` models. Use
  `hotdata.UploadsApi.upload_file(source, ...)` (direct-to-storage) instead.

## [0.8.0] - 2026-07-20

### Changed

- feat(loads): add key parameter to load requests
- feat(databases): add fork endpoint

## [0.7.0] - 2026-07-14

### Changed

- feat(schemas): add key field to table definitions
- feat(tables): support loading from query results

## [0.6.0] - 2026-07-07

### Changed

- feat: support async table loads and append mode
- feat(uploads): support streaming uploads with on-demand part URLs
- **Breaking:** results and query runs are now scoped to a database via the
  required `X-Database-Id` header. The generated `ResultsApi` / `QueryRunsApi`
  methods (`get_result`, `list_results`, `get_query_run`, `list_query_runs`)
  gain a required `x_database_id` argument, and the hand-written ergonomic
  helpers match: `hotdata.arrow.ResultsApi.get_result_arrow` /
  `stream_result_arrow` and `hotdata.query.QueryApi.wait_for_result` take the
  database id, and `QueryApi.query`'s truncation auto-follow forwards the
  query's database scope (the `X-Database-Id` header, or the request-body
  `database_id` when no header is set) to its result and query-run fetches.

## [0.5.0] - 2026-06-28

### Added

- `hotdata.UploadsApi` gains `upload_file(source, ...)`, a transparent
  direct-to-storage upload. Give it a file path, raw `bytes`, or a seekable
  binary file object and it opens an upload session, sends the data **straight
  to object storage** (a single request for a small file, concurrent multipart
  for a large one), and finalizes — returning the `FinalizeUploadResponse`. Your
  bytes never round-trip through the API. Supports a progress callback, an
  auto-scaled (or caller-set) part size, bounded concurrency with a peak-memory
  budget, and idempotent per-part retry (tunable via `part_retry`). Failures
  raise a typed hierarchy under `UploadError`: `StorageError`,
  `StorageTransportError`, `MissingETagError`, `MalformedSessionError`, and
  `SizeLimitError`.
- `hotdata.UploadsApi.upload_stream` uploads `bytes` or a binary stream
  (streamed without buffering) in a single request — the fallback for when
  direct-to-storage uploads aren't available or the source isn't seekable.
- Table loads now accept CSV and JSON source files in addition to Parquet.

### Changed

- Regenerated the client from the updated Hotdata OpenAPI spec.
- Documentation: removed stale datasets references and refreshed the MCP + CLI
  reference.

### Removed

- The datasets API and its related job types have been removed.

## [0.4.1] - 2026-06-19

### Changed

- `Configuration` now defaults to a retry policy that transparently retries
  pre-response connection resets (stale pooled keep-alive connections, e.g.
  `ProtocolError('Connection aborted.', ConnectionResetError)`) on **every**
  method, including `POST`. Such a reset happens before the request reaches the
  server, so retrying on a fresh connection cannot double-execute. Read timeouts
  and status retries stay idempotent-only. Pass an explicit `retries` to
  override (#118).
- chore: make api doc language end-user focused

## [0.4.0] - 2026-06-16

### Added

- `hotdata.query.QueryApi`: enhanced query client that transparently retries
  HTTP 429 (`OVERLOADED`) admission shedding honoring `Retry-After`, and
  auto-follows truncated results to materialize the full row set, guarded by
  configurable `max_auto_rows` (default 1M) and `max_auto_bytes` (default
  64 MiB) ceilings (#688).
- `ResultError` base class for the result-lifecycle exceptions
  (`ResultFailedError`, `ResultTimeoutError`, `ResultTooLargeError`,
  `ResultIncompleteError`, `ResultUnavailableError`) so callers can catch them
  with a single `except`.

### Changed

- `from hotdata import QueryApi` / `ResultsApi` now resolve to the enhanced
  clients (429 retry + truncation auto-follow; Arrow IPC fetch) instead of the
  bare generated classes, so the default happy path gets the safe behavior the
  query contract needs. The raw generated classes remain importable from
  `hotdata.api.query_api` / `hotdata.api.results_api`.

## [0.3.4] - 2026-06-15

### Changed

- feat(queries): add preview and total row count fields

## [0.3.3] - 2026-06-10

### Changed

- chore: regenerate client, drop orphaned sandbox files

## [0.3.1] - 2026-06-06

### Security

- Raised dependency floors to patched releases: `pyarrow >= 14.0.1` (CVE-2023-47248, RCE via unsafe deserialization) and `pydantic >= 2.4.0` (CVE-2024-3772, regex denial of service).

## [0.3.0] - 2026-06-05

### Added

- Transparent API-token → JWT exchange: the client now exchanges an opaque API token for a short-lived JWT on first use and keeps it refreshed, so the wire always carries a current token. Credentials already shaped like a JWT pass through unchanged. Set `HOTDATA_DISABLE_JWT_EXCHANGE` to an affirmative value (`1`, `true`, `yes`, `on`) as a hard escape hatch.
- Managed-catalog editing endpoints: `add_managed_schema` and `add_managed_table` on `ConnectionsApi` and `DatabasesApi`, with new models `AddManagedSchemaRequest`, `AddManagedTableDecl`, `AddManagedTableRequest`, `ManagedSchemaResponse`, and `ManagedTableResponse`.
- Typed `x_database_id` parameter on `SavedQueriesApi.execute_saved_query` (required) and `DatasetsApi.create_dataset`, scoping execution to a database the same way `QueryApi.query` does — no more `_headers` override.
- `database_id` field on `QueryRequest` as a body-level alternative to the `X-Database-Id` header.
- `storage_backend` field on `CreateDatabaseRequest` to select the default catalog's physical backend (`parquet` or `ducklake`).
- `default_catalog` field on `CreateDatabaseRequest` to name the database's auto-created default catalog within its query scope, surfaced on `CreateDatabaseResponse`, `DatabaseDetailResponse`, and `DatabaseSummary`.

## [0.2.6] - 2026-05-29

### Added

- `default_catalog` and `default_schema` fields on `QueryRequest` to control how unqualified table references resolve within an `X-Database-Id` scope.

## [0.2.5] - 2026-05-27

### Changed

- Release 0.2.5

## [0.2.4] - 2026-05-27

### Changed

- Release 0.2.4

## [0.2.3] - 2026-05-22

### Added

- Databases API client (`DatabasesApi`) — create, get, list, delete databases and manage catalog attachments.
- New models: `CreateDatabaseRequest`, `CreateDatabaseResponse`, `DatabaseDetailResponse`, `DatabaseSummary`, `DatabaseAttachmentInfo`, `DatabaseDefaultSchemaDecl`, `DatabaseDefaultTableDecl`, `ListDatabasesResponse`, `AttachDatabaseCatalogRequest`.
- `expires_at` field on `CreateDatabaseRequest` for setting database expiry.
- `connection_types` field on `ListConnectionTypesResponse`; updated `ConnectionTypeDetail` and `ConnectionTypeSummary` models.

## [0.2.2] - 2026-05-20

### Fixed

- Add `ApiClient.close()` and `RESTClientObject.close()` so callers can release urllib3 connection pools and use context managers safely.

## [0.2.1] - 2026-05-20

### Changed

- Regenerated Results API client from the latest OpenAPI spec.

## [0.2.0] - 2026-05-19

### Changed

- Managed database API updates and publish workflow.

## [0.1.0] - 2026-04-25

### Changed

- Initial published release.
