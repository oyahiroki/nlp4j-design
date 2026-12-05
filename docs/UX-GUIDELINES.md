# NLP4J Experience Guidelines v0.1

## Design intent

Familiar, consistent, simple, functional, lightweight, offline-ready. Like a coherent office application family, a user should transfer knowledge between tools. Do not prioritize distinctive styling over recognizable controls.

## Journey

1. Install with the normal package manager, ideally inside an isolated environment. Declare software dependencies; do not block CPU-capable installations for lack of NVIDIA hardware.
2. Start with one command. Show actual model/device, URLs and Ready status after initialization. Explain actionable errors. No implicit external downloads or browser launch beyond documented behavior.
3. Open Web UI and try a sample in Playground. No coding needed. Show progress, formatted JSON, HTTP status and measured round-trip duration (not pure inference latency).
4. Copy/download results. Go to API for reproducible curl examples. About provides version/model/status.
5. Stop with Ctrl+C. Document uninstall and virtual-environment removal; do not imply pip uninstall removes transitive dependencies or external caches.

## Documentation pattern

README: introduction, Quick Start, screenshot if real, Features, Installation, Usage/CLI Options, Web UI, API Endpoints, client examples, compatibility, troubleshooting/security, License, Links. Include a link to https://nlp4j.org/. Use actual screenshots and supported examples only. Separate current capabilities from future plans. No unmeasured performance claims.

## Deployment

Bundle all required runtime UI assets and licenses. Once software and models are installed, core local functionality should work offline. User-initiated links to external websites are allowed. UI and API share the same lifecycle. Do not require an extra JavaScript server or build tool for end users.
