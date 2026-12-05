# Release acceptance checklist

- [ ] Clean venv/package install and no unintended runtime dependencies.
- [ ] Bare command, `--help`, `--version`, named options and invalid values; legacy cases where supported.
- [ ] Default loopback bind; usable URLs and actual version/model/device; Ready only after success; Ctrl+C stops server.
- [ ] Both favicon and PNG return correct image content types and appear in browser.
- [ ] Header matches NLP4J reference; brand opens nlp4j.org in new tab; app name is separate.
- [ ] Playground/API/About navigation, keyboard focus, mobile layout and readable labels.
- [ ] Successful request and JSON display, status and round-trip duration; duplicate prevention, Clear, Copy and Download.
- [ ] Invalid input, HTTP errors, non-JSON response, network failure and recovery; no unsafe HTML rendering.
- [ ] Offline UI without CDN or remote fonts; browser devtools show no unexpected requests/errors.
- [ ] `/api/v1/info`, actual API and legacy routes match README; unknown routes and excessive body rejected as documented.
- [ ] GPU/CPU behavior where applicable, unavailable explicit GPU produces clear failure; do not claim untested hardware support.
- [ ] Release archive contains web assets, logo files, Bootstrap license, version and documentation.
- [ ] Security review: input/log privacy, local binding, no public unauthenticated exposure, static allowlist, concurrency/timeouts appropriate to deployment.
- [ ] Record actual automated results and manual tests not performed.
