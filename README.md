<!-- SIMPLY ENGINEERED / PROJECT 01 -->
<p align="center"><img src="assets/banner.svg" width="100%" alt="Work. In flow. From request to resolution. A reliable operational lifecycle."></p>

# ops-flow

**Python 3.10+ · WORKFLOW AUTOMATION · Educational portfolio prototype**

[Simply Engineered](https://github.com/simpedro) · [Source](app.py) · [Tests](test_app.py) · [CI](.github/workflows/tests.yml)

Idempotent creation, atomic state transitions, owner checks and status counts. Local SQLite demo; authentication, SLA timers and deployment are not implemented.

<p align="center"><img src="assets/flow.svg" width="100%" alt="The sample creates, claims and closes one request, returning `{&quot;closed&quot;: 1}`."></p>

## How it works

| Stage | Implementation |
| --- | --- |
| **01 · Open** | Unique request ID |
| **02 · In review** | Claim by owner |
| **03 · Closed** | Atomic closure |

## Architecture

<p align="center"><img src="assets/architecture.svg" width="100%" alt="Open → In review → Closed; SQLite · requests table"></p>

## Run the demo

Python 3.10 or later; no third-party dependencies.

```bash
git clone https://github.com/simpedro/ops-flow.git
cd ops-flow
python app.py
python -m unittest -v
```

**Expected behavior:** The sample creates, claims and closes one request, returning `{"closed": 1}`.

## Repository structure

- `app.py` — Implementation and sample scenario
- `test_app.py` — Regression tests
- `assets/` — Original animated SVG illustrations
- `.github/workflows/` — Continuous integration

## Scope and privacy

An educational portfolio prototype inspired by common operational automation challenges. All examples are fictional and the implementation is newly written; this is not a production system or a copy of employer-owned software. No corporate data, endpoints, credentials, internal names or production source code are included. Visuals illustrate the local sample; they are not live dashboards.

---

<p align="center"><strong>simpedro.</strong> · Made with curiosity. Built with purpose.<br><sub>SIMPLY ENGINEERED / 01</sub></p>
