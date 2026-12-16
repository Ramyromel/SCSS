# SCSS Architecture and Implementation Boundary

## Status

This document describes a **proposed architecture**. The current repository contains specifications, diagrams and a browser demonstration. It does not contain the runtime source code needed to verify that the architecture has been implemented.

## Conceptual model

The research drafts describe several related concepts:

- Constitutional policy evaluation.
- Human dignity and other policy constraints.
- Risk and temporal-impact assessment.
- Audit/event recording.
- Governance and controlled policy evolution.
- Anti-capture monitoring.

These are research concepts, not verified runtime modules. Different drafts use different names, layer counts and component boundaries. Until a versioned architecture decision record resolves those differences, no single diagram should be treated as the authoritative implementation architecture.

## Required runtime contract

A future implementation must specify and test the following boundary:

1. **Input:** canonical request/action, actor identity, context, policy version and evidence references.
2. **Decision:** deterministic, versioned evaluation result with rule IDs, reasons and uncertainty/failure state.
3. **Enforcement:** the protected operation must not execute unless an explicit allow decision is valid for the exact request, actor, context and policy version.
4. **Audit:** append an integrity-protected event containing the request digest, decision, policy version, actor, timestamp and outcome.
5. **Failure behavior:** missing policy, unavailable evaluator, invalid identity, malformed evidence, timeout or audit failure must have documented fail-closed behavior where safety requires it.
6. **Verification:** tests must prove that alternate routes cannot bypass the enforcement boundary.

## Evidence required

The architecture is not verified until the repository includes source code, build instructions, interface contracts, threat model, tests and reproducible test outputs. See [Claims & Evidence](claims-evidence.md) and [Review Readiness](review-readiness.md).
