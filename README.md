# ops-flow

**Operational request lifecycle and status tracking.**

A standalone, educational portfolio prototype inspired by common operational automation challenges. All examples are fictional and the implementation is newly written; this is not a production system or a copy of employer-owned software.

## What it demonstrates

Idempotent request creation, atomic state transitions, owner checks and status counts. SQLite is used for a local demonstration; authentication, SLA timers and deployment are outside its scope.

## Quick start

Requires Python 3.10+; no third-party dependencies.

```bash
python app.py
python -m unittest -v
```

## Structure

- `app.py`: implementation and sample scenario
- `test_app.py`: regression tests

## Privacy

No corporate data, endpoints, credentials, internal names or production source code are included.
