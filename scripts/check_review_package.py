#!/usr/bin/env python3
"""Small integrity checks for the public SCSS review package."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    "README.md", "LICENSE", "CITATION.cff", "mkdocs.yml",
    "docs/index.md", "docs/architecture.md", "docs/testing.md",
    "docs/whitepaper.md", "docs/claims-evidence.md", "docs/review-readiness.md",
]
errors = []
for item in required:
    if not (ROOT / item).is_file():
        errors.append(f"Missing required file: {item}")

readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""
claims = (ROOT / "docs/claims-evidence.md").read_text(encoding="utf-8") if (ROOT / "docs/claims-evidence.md").exists() else ""
testing = (ROOT / "docs/testing.md").read_text(encoding="utf-8") if (ROOT / "docs/testing.md").exists() else ""

for phrase, text, label in [
    ("does not currently contain a verifiable scss runtime implementation", readme.lower(), "README runtime-status disclosure"),
    ("unverified", claims.lower(), "claims register status vocabulary"),
    ("no runtime test suite is included", testing.lower(), "testing-status disclosure"),
]:
    if phrase not in text:
        errors.append(f"Missing required disclosure: {label}")

if errors:
    print("\n".join(f"ERROR: {item}" for item in errors))
    sys.exit(1)

print("Review package integrity checks passed.")
print("These checks validate documentation consistency only; they do not test or verify an SCSS runtime.")
