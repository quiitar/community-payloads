#!/usr/bin/env python3
"""Validate every payload in payloads/ against schema.json.

Checks:
  * JSON syntax;
  * strict schema conformance (additionalProperties: false);
  * unique payload ids;
  * parser.exclude_name_regex compiles as a regular expression.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schema.json"
PAYLOADS_DIR = ROOT / "payloads"


def main() -> int:
    errors: list[str] = []

    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except Exception as exc:  # noqa: BLE001 - report any schema problem as a failure
        print(f"ERROR: invalid schema.json: {exc}")
        return 1

    validator = Draft202012Validator(schema)
    files = sorted(PAYLOADS_DIR.glob("*.json"))
    if not files:
        print("ERROR: no payload files found in payloads/")
        return 1

    seen_ids: dict[str, Path] = {}
    for path in files:
        rel = path.relative_to(ROOT)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: invalid JSON: {exc}")
            continue

        schema_errors = sorted(
            validator.iter_errors(data),
            key=lambda e: (list(e.absolute_path), e.message),
        )
        for err in schema_errors:
            loc = ".".join(str(p) for p in err.absolute_path) or "<root>"
            errors.append(f"{rel}: schema error at {loc}: {err.message}")

        if isinstance(data, dict):
            payload_id = data.get("id")
            if isinstance(payload_id, str):
                if payload_id in seen_ids:
                    errors.append(
                        f"{rel}: duplicate id '{payload_id}' "
                        f"(already used in {seen_ids[payload_id]})"
                    )
                else:
                    seen_ids[payload_id] = rel

            parser = data.get("parser")
            regex = parser.get("exclude_name_regex") if isinstance(parser, dict) else None
            if isinstance(regex, str):
                try:
                    re.compile(regex)
                except re.error as exc:
                    errors.append(
                        f"{rel}: parser.exclude_name_regex does not compile: {exc}"
                    )

    if errors:
        print("Validation failed:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: {len(files)} payload(s) validated against schema.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
