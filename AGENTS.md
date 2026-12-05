# AGENTS.md — NLP4J application standards

Apply these rules when creating or modifying NLP4J applications. Read the relevant files in `docs/` before changing UI, CLI, API or packaging. In an existing application, preserve documented compatibility and report conflicts rather than silently replacing established interfaces.

## Goal

A user familiar with one NLP4J application should recognize and operate another without learning a new UI. Prefer familiar Bootstrap conventions over novel styling.

## Required baseline for new local HTTP services

- One command starts the HTTP server with Web UI and REST API on the same port. Default bind is `127.0.0.1`; default port is `8080` unless an existing documented default must be retained.
- Use named options `--host`, `--port` (`-p`), `--help`, `--version`. Where relevant use `--model` (`-m`), `--device auto|cpu|gpu`, `--open-browser`. Do not invent numbered model selectors for new interfaces. Server-only commands need no `serve`; multi-function commands may use `serve`.
- Print application/version, model/device if relevant, host/port, Web UI URL, actual REST API URL, status and stop instructions. Print Ready only after initialization succeeds.
- Use Bootstrap 5 standard layout and controls, local bundled assets, common favicon and 28px logo, dark header `NLP4J | Application Name`. Link logo and NLP4J text to `https://nlp4j.org/` in a new tab with `rel="noopener noreferrer"`.
- For a local API playground, use Playground / API / About in that order. Provide labeled inputs, a blue primary action and secondary Clear. Show formatted JSON, HTTP status and round-trip duration; enable Copy/Download when a JSON response is available. Show loading and error states; prevent duplicate submissions.
- Use relative same-origin API paths, `GET /api/v1/info`, and domain-specific `/api/v1/...` endpoints. Keep existing response schemas and legacy endpoints when migrating. Do not claim unsupported endpoints are implemented.
- No required CDN, Node.js, React, tracking or remote fonts in the runtime UI. Do not use untrusted HTML injection. Keep input text out of default logs. Restrict static file paths; validate inputs and enforce size limits. Do not expose unauthenticated services publicly.
- Package web assets in release artifacts and verify the installed package, not only the source tree. Hardware checks belong at startup; do not reject CPU-capable tools at installation merely because a GPU is absent.
- Update README with Quick Start, CLI options, Web UI, API examples, compatibility, security and license. Do not claim performance or tests that were not measured.

## Scope and workflow

1. Inspect the existing app and identify compatibility constraints.
2. Read `docs/UI-GUIDELINES.md`, `CLI-GUIDELINES.md`, `API-GUIDELINES.md`, `UX-GUIDELINES.md` and `INTEGRATION.md` as applicable.
3. Reuse `web/` common assets; adapt only application-specific form, API paths and data visualization. No unrelated refactoring.
4. Run tests and review `docs/ACCEPTANCE-CHECKLIST.md`. Report changed files, tests actually run, remaining manual checks and deliberate deviations.

`--check`, `--no-ui`, `--workers`, `--config`, `--log-level` and extended metadata are optional proposals; implement only if the task requires them. Never advertise placeholders as working features.

## Visual Design Philosophy

NLP4J intentionally adopts the familiar visual language of Bootstrap.

Bootstrap is not merely a CSS framework used for implementation convenience. It is the standard visual language of NLP4J applications.

The goal is not to create visually novel interfaces, but to provide familiar, predictable, readable, and consistent user experiences.

### Design Rules

- Use standard Bootstrap components and utility classes whenever possible.
- Preserve Bootstrap's default visual appearance unless there is a functional reason to change it.
- Minimize custom CSS and JavaScript.
- Avoid unnecessary gradients, shadows, transparency, glassmorphism, and decorative animations.
- Avoid excessive use of cards, rounded corners, and decorative icons.
- Prioritize information hierarchy, readability, accessibility, and usability.
- Use consistent terminology, layout, navigation, and interaction patterns across applications.
- Do not redesign existing interfaces merely to follow current design trends.
- Maintain long-term stability of the user experience.
- Introduce new dependencies only when they provide clear functional benefits.

The user interface should help users focus on their work rather than on the interface itself.

