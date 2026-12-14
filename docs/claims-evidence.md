# SCSS Claims and Evidence Register

**Register version:** 1.0  
**Scope:** Public repository state reviewed on branch `main` at commit `60c70766c0779e12514fda7c8c96dcce53c503b7`.  
**Rule:** A claim is not verified merely because it appears in a README, whitepaper, diagram, badge or demonstration.

## Status vocabulary

- **DOCUMENTED:** described in research material; not proof of implementation.
- **IMPLEMENTED:** source code exists at a pinned commit; correctness is not implied.
- **VERIFIED:** evidence and reproducible tests support the specific claim.
- **UNVERIFIED:** evidence required to substantiate the claim is absent or insufficient.
- **CONTRADICTED:** inspected repository evidence conflicts with the claim.
- **PLANNED:** future work, not implemented.

## Claim register

| ID | Claim | Current status | Evidence required to change status |
|---|---|---|---|
| SCSS-C001 | SCSS is a research proposal for infrastructure-level AI governance | DOCUMENTED | Stable scope and versioned specification |
| SCSS-C002 | A browser-based interactive lab exists | IMPLEMENTED — DEMO ONLY | Browser source is present; this does not verify governance enforcement |
| SCSS-C003 | The browser lab's keyword fallback is a reliable risk classifier | UNVERIFIED / NOT CLAIMED | Validated dataset, baseline comparisons, calibration and independent evaluation |
| SCSS-C004 | SOVEREIGN CORE contains approximately 11,000 lines of Rust | UNVERIFIED; not present in inspected tree | Source tree, pinned commit, reproducible LOC command and scope definition |
| SCSS-C005 | Runtime has zero unsafe Rust | UNVERIFIED; no Rust source/build manifest in inspected tree | Complete source, dependency/build configuration and automated unsafe-code audit |
| SCSS-C006 | Runtime test suite has 188+ passing tests | UNVERIFIED; no test suite/results in inspected tree | Test source, exact command, CI run, raw logs and pinned commit |
| SCSS-C007 | Adversarial survival rate is 85.7% | UNVERIFIED | Scenario corpus, threat model, scoring rules, raw results and independent reproduction |
| SCSS-C008 | Enforcement is non-bypassable | UNVERIFIED | Threat model, complete mediation proof argument and bypass/negative tests |
| SCSS-C009 | Audit ledger is immutable or append-only | UNVERIFIED | Implementation, storage threat model, tamper tests and independent inspection |
| SCSS-C010 | Governance changes require independent multi-signature approval | DOCUMENTED; implementation UNVERIFIED | Signature verification code, key/role model, replay protection and tests |
| SCSS-C011 | SCSS is production-hardened or battle-tested | UNVERIFIED; not supported by current repository evidence | Production deployment evidence, security assessment, incident/limitations disclosure and reproducible tests |
| SCSS-C012 | SCSS is suitable for national or institutional deployment | PLANNED / UNVERIFIED | Deployment architecture, assurance case, legal/security review and operational validation |
| SCSS-C013 | SCSS is the first formal AI Constitutional Operating System | UNVERIFIED novelty claim | Systematic literature review, explicit novelty criteria and independent scholarly assessment |
| SCSS-C014 | Formal proof sketches establish deployed-system security properties | UNVERIFIED; specification argument only | Formal model, assumptions, machine-checkable proof where feasible, implementation correspondence and independent verification |

## Repository evidence observed

At the reviewed `main` commit, the tracked tree contained documentation, diagrams, `index.html`, citation/license files and a documentation deployment workflow. It did not contain a Rust source tree, `Cargo.toml`, Python service package, runtime build manifest, or automated runtime test directory.

The interactive page includes a local weighted-score calculation and a keyword-based fallback function. These are demonstration behavior, not empirical evidence that the proposed runtime exists or enforces the described policies.

## Updating this register

For every change:

1. Assign a stable claim ID.
2. State the exact falsifiable claim and scope.
3. Link evidence at an immutable commit or release.
4. Include reproduction steps and raw outputs.
5. Record limitations and contrary evidence.
6. Have a reviewer other than the claim author assess the evidence.
7. Change status only when the acceptance criteria are met.

Do not delete failed results or replace them with summaries. Preserve historical evidence and explain corrections.
