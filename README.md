# SCSS — Sovereign Constitutional Security Stack

> **Research status: specification and interactive demonstration. This repository does not currently contain a verifiable SCSS runtime implementation.**

SCSS is a research proposal for infrastructure-level governance of AI systems. Its documents describe constitutional policies, risk evaluation, auditability, governance and anti-capture mechanisms. These are design goals and proposed mechanisms—not claims that a production system currently enforces them.

- **Research specification:** [Whitepaper](docs/whitepaper.md)
- **Architecture and boundaries:** [Architecture](docs/architecture.md)
- **Claims and evidence register:** [Claims & Evidence](docs/claims-evidence.md)
- **Independent review procedure:** [Review Readiness](docs/review-readiness.md)
- **Demonstration:** [Interactive Lab](https://ramyromel.github.io/SCSS/)

## Current verification status

| Area | Status | What is available |
|---|---|---|
| Concept and research proposal | DOCUMENTED | Research documents and architecture diagrams |
| Browser demonstration | IMPLEMENTED — DEMO ONLY | Static HTML/JavaScript heuristic simulator |
| Runtime enforcement engine | NOT PRESENT IN THIS REPOSITORY | No Rust/Python service source or build manifest is present on this branch |
| Automated runtime tests | NOT PRESENT | No reproducible test suite or test report is included |
| Adversarial results and survival percentages | UNVERIFIED | No raw datasets, harness, run logs or reproduction instructions are included |
| Security properties (non-bypassability, immutability, anti-capture) | UNVERIFIED | Specification-level goals; no implementation proof |
| Independent review | NOT YET COMPLETED | Review package is being prepared |

**Important:** The interactive lab calculates illustrative scores in the browser. Its keyword-based fallback is a heuristic demonstration, not an AI safety classifier, constitutional enforcement mechanism, or empirical validation. A successful browser interaction is not evidence that a runtime gateway or enforcement engine exists.

## What this repository contains

- Research specifications and conceptual architecture.
- A static interactive demonstration.
- Diagrams and supporting documentation.
- A review-readiness process and claim-to-evidence register.

## What is required to claim an implemented system

A future implementation submission must include, at minimum:

1. Versioned source code and build manifests for every claimed runtime component.
2. A documented execution boundary showing how every protected operation is mediated.
3. Tests for allow, deny, hold, failure, bypass attempts, privilege escalation and recovery.
4. Raw test output, environment details, exact commit identifiers and reproducible commands.
5. Security analysis, threat model, dependency inventory and limitations.
6. Evidence supporting every numerical performance or adversarial-resilience claim.

Until those artifacts are present and independently checked, implementation and effectiveness claims remain **UNVERIFIED**.

## Naming and version discipline

SCSS is the repository-level research project name. Names such as SOVEREIGN CORE, AI-COS, HDPL, HDF, ACA, EMS, TRS, AMAS and MDD refer to concepts or proposed components in the research documents. Their presence in a specification does not establish that corresponding software modules exist.

The documents contain historical drafts and version labels. The [claims register](docs/claims-evidence.md) identifies their verification status. Do not treat draft versions as a single released runtime.

## Citation

See [CITATION.cff](CITATION.cff). Cite the research proposal as a proposal, not as a validated production system.

## License

The repository's declared license is **CC BY-NC-ND 4.0**. See [LICENSE](LICENSE). This license applies to the materials in this repository; it does not grant rights to third-party dependencies or external resources.

## Disclaimer

SCSS is research material and a demonstration. It is not a certified safety system, security product, legal compliance tool, or substitute for qualified human review. No guarantee of preventing harmful AI outputs, operator bypass, institutional capture, or regulatory non-compliance is made.
