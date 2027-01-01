# CAIN-42 Program Synthesis Playground (Open Core)

**Tiny deterministic task/solver sandbox for program-synthesis experiments.**

A small, no-GPU playground with JSON tasks (input/output examples), a verifier, and baseline solvers. Intended as an approachable open-core lab for CAIN-42 style synthesis/evaluation work.

Open Core #12 in the CAIN-42 open-core series.

## Quickstart
```bash
pip install -e .
synthplay list-solvers
synthplay run --task tasks/double.json --solver double
```

## Task format
```json
{"name":"double","examples":[{"input":1,"output":2},{"input":3,"output":6}]}
```

## Add your own
- add a task JSON in `tasks/`
- add/register a solver in `src/synthplay/core.py`
- run `synthplay run ...`

## License
Apache-2.0 © 2026 FIRME AI CORPORATION.

## CAIN-42 development benchmarks

The [D016–D021 benchmark specification](D016-D021-BENCHMARKS.md) describes comparison units, pairing and resource accounting. See the [canonical reports and evidence](https://github.com/cainstudio/cain-42-public-evidence/tree/main/research/d016-d021). This sandbox does not include the sealed study generators or an independent holdout.
