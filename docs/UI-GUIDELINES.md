# NLP4J UI Guidelines v0.1

## Visual baseline

Bootstrap 5 standard colors, system fonts, white background, light gray secondary surfaces, dark `bg-dark` header, `btn-primary` main action and `btn-outline-secondary` secondary actions. Avoid custom visual effects, excessive whitespace and new CSS frameworks. Bootstrap 5.1.1 is the reference asset version; upgrade deliberately and retest all consumers.

| Component | Convention |
|---|---|
| Header | `navbar navbar-dark bg-dark`, inner `container` |
| Brand | supplied PNG 28×28, `me-2 rounded`, white NLP4J text; link both to https://nlp4j.org/ with target `_blank` and rel `noopener noreferrer` |
| Title | `NLP4J | Application Name` in header and document title |
| Favicon | `/favicon.ico`, use supplied ICO |
| Main | `container py-4`, `h3` page title, muted short description |
| Navigation | `nav nav-tabs mb-4`, Playground / API / About |
| Input | `form-label`, `form-control`, model read-only when selected at startup |
| Actions | domain-specific Analyze/Search/Generate Embedding/Classify, Clear as secondary |
| Result | `pre.nlp4j-result.bg-light.border.rounded.p-3`, heading `Result (JSON)` |
| Footer | application name/version, status; `border-top bg-light` |

## Interaction

Playground opens by default. Use a meaningful sample input where applicable. API includes actual curl examples; About shows real server information. Use accessible labels, visible keyboard focus, semantic buttons, `aria-current` for navigation and live status. Do not convey errors by color alone. On smaller screens wrap header and actions, avoid whole-page horizontal overflow; long JSON scrolls within its own pane.

Disable execution and Clear during an in-flight request; always restore controls on failure. Do not display stale output as a new result. Copy errors must be explained (clipboard can require a secure context). Keep HTTP status/duration visible when reporting copy feedback. Use textContent to display input or JSON, never innerHTML for untrusted content.

The supplied `web/index.html` is the canonical markup example. Common helpers are in `web/nlp4j.js`; app-specific logic belongs in `web/app.js`. Additional views (Table, visualization, Data, Models, Settings, Logs) are optional when useful, not empty placeholders. Localize consistently if a Japanese UI is added; English is the reference default.
