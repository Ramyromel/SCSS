# SCSS Human Review Readiness

## Current decision

**Status: suitable for scoped conceptual review; not ready for implementation, security-assurance or empirical-results review.**

The current repository can be reviewed for research framing, definitions, assumptions, architecture proposals and internal consistency. It cannot yet support a claim that a working enforcement runtime has passed independent technical verification.

## Review tracks

### Track A — Research and conceptual review

Reviewers may assess:

- Problem statement and research contribution.
- Definitions and terminology.
- Assumptions, normative choices and limitations.
- Mathematical definitions and whether they are operationally measurable.
- Related work, citations and novelty claims.
- Consistency between architecture drafts.

A reviewer should distinguish a proposed mechanism from an implemented or validated mechanism.

### Track B — Software and security review

**Blocked pending implementation evidence.** Before opening this track, publish:

- Complete source tree and build manifests.
- Reproducible build and test commands.
- Runtime/API contracts and trust boundaries.
- Threat model and attacker capabilities.
- Negative, bypass, replay, identity and failure-mode tests.
- Raw CI logs and test artifacts tied to a commit.
- Dependency inventory and security scan results.

### Track C — Empirical evaluation

**Blocked pending reproducibility package.** Before opening this track, publish:

- Scenario dataset and provenance.
- Inclusion/exclusion rules and scoring rubric.
- Baselines and comparator definitions.
- Full per-scenario outcomes, including failures.
- Statistical method and uncertainty.
- Execution environment and exact commit.
- Independent reproduction report.

## Reviewer workflow

1. Pin the exact commit under review.
2. Read the scope and claims register before evaluating conclusions.
3. Classify each reviewed statement as documented, implemented, verified, unverified, contradicted or planned.
4. File issues with a claim ID, evidence link, reproduction steps and severity.
5. Give authors an opportunity to respond with evidence, not rhetoric.
6. Record accepted, rejected and unresolved objections.
7. Publish the review outcome and known limitations.

## Acceptance criteria for a technical review

A technical review may be marked **READY** only when:

- The reviewed implementation is present and pinned.
- A clean build succeeds from documented instructions.
- Tests are reproducible and their raw outputs are available.
- Every security-critical claim maps to implementation and tests.
- Failure and bypass paths are explicitly tested.
- No unresolved critical/high-severity issue is hidden or silently waived.
- Independent reviewers can reproduce the material results.

Passing these criteria makes the package reviewable; it does not predetermine a positive review outcome.

## Review integrity

- Do not label author self-review as independent review.
- Do not equate a passing unit test with proof of a broad security property.
- Do not infer production readiness from a successful demo.
- Preserve failed runs and negative findings.
- Record reviewer conflicts of interest and review scope.
