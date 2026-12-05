# Integration guide

## Copy-based adoption (v0.1)

Copy `web/` to your package's web directory. Shared files: Bootstrap CSS/license, favicon.ico/png, nlp4j.css and nlp4j.js. App files: index.html and app.js. Set actual title, inputs, endpoint, sample, links and result filename. Keep a record of the shared UI version (0.1.0). Copy this project's AGENTS.md and docs into the app or reference their accessible repository location. This is not a runtime package dependency.

## Python HTTPServer

Use the explicit ASSETS mapping in `examples/server.py`. For ginzaserver, add `/favicon.ico`, `/static/favicon.png` and `/static/nlp4j.js` to the existing mapping; preserve existing API handlers and model logic. Replace only the shared CSS/JS and adapt the existing index/app files. `web/index.html` and `web/app.js` are a demo, not drop-in GiNZA business logic. Preserve the model field and existing API routes when migrating.

With setuptools, include assets in the wheel:

```toml
[tool.setuptools.package-data]
ginzaserver = ["web/*"]
```

Use the actual package name. Verify a built wheel contains all assets and install it into a clean venv. Keep package version metadata consistent. The example is plain source, not a publishable Python package.

## Java / other servers

Use the same HTML/CSS/JS and map the exact URLs to packaged resources. Preserve UTF-8 and JSON content types. For a context path or reverse proxy subpath, adapt root-relative asset/API URLs consistently; baseline assumes deployment at `/`. Configure a CSP compatible with local external script/style files. No inline script required.

## Static-only apps

The shared logo, header, typography, navigation and helpers can be reused without an API. Omit unsupported tabs/actions and describe actual data sources; do not display invented server status. Do not assume `file://` supports fetch or clipboard; use a local HTTP server as needed.

## Version upgrades

Update shared assets together, keep Bootstrap license, compare UI and API behavior, run acceptance checks, record migration notes. Never overwrite app-specific business logic just to adopt a UI change.
