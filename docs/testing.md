# Testing and Verification Status

## Current status: no runtime test suite is included

The current `main` tree inspected for this review contains no runtime source tree, build manifest, automated test suite or raw test-result bundle. Therefore statements in older drafts about test counts, passing tests, adversarial survival rates or production hardening are **UNVERIFIED** from this repository.

The browser lab is an illustrative demonstration. Its local calculations and keyword-based fallback are not runtime tests and must not be counted as evidence of enforcement effectiveness.

## Required test package for a future implementation

Every submitted test result must identify:

- Exact repository URL, branch and commit SHA.
- Operating system, architecture, compiler/runtime and dependency versions.
- Exact commands and exit codes.
- Test source and fixture data.
- Raw machine-readable output and human-readable summary.
- Known exclusions, skipped tests, flaky tests and limitations.

## Minimum verification matrix

| Test class | Required evidence |
|---|---|
| Build | Clean build from a fresh checkout |
| Unit | Deterministic tests for policy parsing and evaluation |
| Integration | End-to-end request-to-decision-to-enforcement path |
| Negative | Invalid, missing, stale or contradictory evidence is rejected |
| Bypass | Alternate APIs, direct calls and privileged actors cannot skip enforcement |
| Identity | Actor identity and authorization are bound to the exact operation |
| Replay | Expired, duplicated or context-mismatched approvals are rejected |
| Audit | Tampering, truncation and missing audit writes are detected |
| Failure | Timeouts, dependency failures and malformed inputs follow documented policy |
| Reproducibility | Independent reviewer can reproduce the reported results |

## Adversarial metrics

A percentage such as a survival rate is not meaningful without a published scenario corpus, threat model, scoring rubric, expected outcomes, execution harness, raw per-scenario results and independent reproduction. Until these are supplied, numerical resilience claims remain **UNVERIFIED**.

See [Claims & Evidence](claims-evidence.md) for the current claim classifications.
