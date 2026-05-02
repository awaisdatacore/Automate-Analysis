#!/usr/bin/env python3
"""Simple smoke-test harness for analytics agent specs."""
from pathlib import Path

REQUIRED_SECTIONS = ["# ", "## Responsibilities", "## Inputs", "## Outputs"]
AGENT_FILES = [
    "analysis-agent/README.md",
    "data-exploration-agent/README.md",
    "model-performance-agent/README.md",
    "summary-statistics-agent/README.md",
    "comparison-agent/README.md",
    "data-quality-agent/README.md",
]


def validate_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    for section in REQUIRED_SECTIONS:
        if section not in text:
            errors.append(f"Missing section '{section}'")
    return errors


def main() -> int:
    root = Path(__file__).parent
    failures = 0

    for rel in AGENT_FILES:
        file_path = root / rel
        if not file_path.exists():
            print(f"[FAIL] {rel}: file missing")
            failures += 1
            continue

        errors = validate_file(file_path)
        if errors:
            print(f"[FAIL] {rel}")
            for err in errors:
                print(f"  - {err}")
            failures += 1
        else:
            print(f"[PASS] {rel}")

    if failures:
        print(f"\n{failures} file(s) failed validation")
        return 1

    print("\nAll agent specs passed validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
