# nlp4j-design

NLP4J application UI and experience guidelines, reusable web assets and a runnable reference template.

**Familiar. Consistent. Simple. Functional. Lightweight. Offline-ready.**

NLP4J: https://nlp4j.org/ | Reference application: https://pypi.org/project/ginzaserver/0.2.0/

## Quick Start / 動作確認

Python 3.8+（デモは標準ライブラリのみ）。展開したディレクトリで:

```bash
python3 examples/server.py --port 8080 --open-browser
```

Open http://127.0.0.1:8080/. Ctrl+C stops the server.

```bash
curl -X POST -H 'Content-Type: application/json' -d '{"text":"こんにちは"}' http://127.0.0.1:8080/api/v1/analyze
```

デモは文字列とUnicodeコードポイント数を返すだけです。GiNZAやモデルによる解析は行いません。Node.js、CDN、追加のPython依存関係は不要です。

## Repository layout

| Path | Purpose |
|---|---|
| `AGENTS.md` | AI coding agents: entry point and mandatory rules |
| `docs/UI-GUIDELINES.md` | Visual design and HTML conventions |
| `docs/CLI-GUIDELINES.md` | Command line and startup conventions |
| `docs/API-GUIDELINES.md` | HTTP/JSON conventions |
| `docs/UX-GUIDELINES.md` | Installation, execution, errors and documentation |
| `docs/INTEGRATION.md` | How to adopt in Python/Java/static apps |
| `docs/ACCEPTANCE-CHECKLIST.md` | Release verification |
| `web/` | Common assets and customizable HTML/JS template |
| `examples/server.py` | Runnable local HTTP demo |
| `tests/test_server.py` | Standard-library HTTP tests |
| `THIRD-PARTY-NOTICES.md` | Vendored assets and branding |

## Adoption

Copy `web/` into the application package. Keep `bootstrap.min.css`, `nlp4j.css`, `nlp4j.js` and both logo assets unchanged unless the shared version is intentionally updated. Customize `index.html` and `app.js`; wire them to the actual application REST API. Use the guidelines even in non-Python projects. The shared repository is a source/template distribution, not a new required runtime dependency or PyPI package.

For AI coding tools, copy `AGENTS.md` and `docs/` into the target repository or explicitly give the agent access to this repository. Ask it to follow the rules and report deviations. Do not assume every tool discovers AGENTS.md automatically.

## Version and status

Version 0.1.0 is a proposed initial standard based on the ginzaserver 0.2.0 development conversation, its local source and README. Bootstrap 5.1.1 is retained for compatibility, not selected as the newest release. `--check`, `--no-ui`, richer device metadata and other extensions remain proposals, not mandatory implemented features. The example server is for trusted local development only.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

See the acceptance checklist for manual browser tests. No public deployment or package publication is included.

## License

Proposed project license: Apache-2.0 (consistent with ginzaserver). Confirm before publishing. Bootstrap retains its MIT license. NLP4J branding assets are not automatically licensed for unrelated branding uses; confirm logo usage terms with the owner.
