# NLP4J CLI Guidelines v0.1

## Command contract

Server-only application: `ginzaserver --port 8080 --model ja_ginza`. Multi-function application: `<application> serve --port 8080`. Bare server-only command starts with sensible defaults. Use argparse or equivalent. The reference baseline is IPv4.

| Option | Default | Applicability |
|---|---|---|
| `--host` | `127.0.0.1` | HTTP server |
| `-p`, `--port` | `8080` | HTTP server; integer 1–65535 |
| `-m`, `--model` | app-specific | model-backed apps |
| `--device` | `auto` | device-aware apps; auto/cpu/gpu |
| `--open-browser` | off | local Web UI; attempt only when requested |
| `--version` | — | version then exit |
| `-h`, `--help` | — | help then exit |

Help and version should not load models or start servers; import-heavy applications should defer initialization where practicable. Validate inputs and report errors with nonzero exit status. Existing port defaults may be preserved with documentation. Legacy ginzaserver positional `8888 0`/`8888 1` remains supported; reject mixing with named port/model. Do not force legacy syntax on new apps.

## Startup output

```text
NLP4J | GiNZA Server 0.2.0
Model   : ja_ginza
Device  : CPU
Host    : 127.0.0.1
Port    : 8080

Web UI  : http://127.0.0.1:8080/
REST API: http://127.0.0.1:8080/api/v1/analyze
Status  : Ready
Press Ctrl+C to stop.
```

Omit irrelevant model/device fields. Use actual initialized values. For `0.0.0.0`, display a usable localhost URL and a warning about network exposure. Handle browser launch failure without losing the manual URL. Stop cleanly on Ctrl+C; support termination signals where appropriate.

## Device behavior

`auto`: prefer supported acceleration if usable, otherwise CPU if supported. CPU fallback is normal, not an error. `cpu`: force CPU. `gpu`: require usable GPU backend; fail clearly when unavailable. Do not equate GPU detection with successful inference. Model loading errors must not be labeled Ready. Hardware-specific apps may require acceleration at runtime and document this. No arbitrary unmeasured RAM thresholds.

## Optional extensions (not implemented by the baseline demo)

`--check` (diagnostics without serving), `--no-ui`, `--config`, `--workers`, `--log-level`. If implemented, document actual semantics; diagnostics must distinguish detected hardware, available backend and tested inference.
