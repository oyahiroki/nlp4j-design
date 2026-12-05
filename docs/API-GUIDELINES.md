# NLP4J API Guidelines v0.1

Serve UI and JSON API on one origin, one port, with `GET /` for UI. Use relative browser URLs. Prefer `/api/v1/` for new interfaces; preserve published legacy routes and schemas during migrations.

## Shared information endpoint

`GET /api/v1/info` returns actual metadata, for example:

```json
{"name":"ginzaserver","version":"0.2.0","model":"ja_ginza","status":"ready"}
```

`name`, `version`, `status` are the proposed common baseline; `model` is required only for relevant model-backed apps. Actual `device` is a recommended optional extension. Do not leak local paths, secrets or input documents. Use status values truthfully; do not claim full health checks from a metadata response.

## Application endpoints

| Path | Purpose | Status |
|---|---|---|
| `/api/v1/analyze` | text analysis | ginzaserver GET/POST; demo POST only |
| `/api/v1/search` | search | design candidate |
| `/api/v1/embeddings` | vector generation | design candidate |
| `/api/v1/classifications` | classification | design candidate |

POST JSON for text and structured inputs; GET can be supported for short queries. Use `application/json; charset=utf-8` responses and preserve Japanese text. Do not force all services to use identical business response schemas. Example analysis request: `{"text":"こんにちは"}`. GiNZA keeps `type`, `sents`, `tokens`, and token fields unchanged. Its legacy `GET /?text=...` and `POST /` remain supported; do not apply those legacy paths to unrelated apps.

## Errors and safety

Use meaningful HTTP codes: 400 invalid data, 404 unknown route, 413 oversized body, 415 unsupported content type when enforced, 500 internal error. Recommended simple error response: `{"error":"Human-readable message"}`. Do not send tracebacks to clients. Apply bounded request sizes (4 MiB in ginzaserver/demo), app-specific validation, timeouts and appropriate concurrency limits. Avoid permissive CORS for local-only services. Explicitly allowlist static files and use correct MIME types. Consider Host/Origin validation for hardened local deployments; local loopback alone is not full security. No public exposure without authentication, TLS and suitable production server protections. OpenAPI is optional; keep documentation aligned with implemented routes.
