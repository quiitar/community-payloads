#!/usr/bin/env python3
"""Validate the schema and every source payload."""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

ROOT = Path(__file__).resolve().parent.parent
MAX_PAYLOADS = 256
MAX_PAYLOAD_BYTES = 16 * 1024
MAX_BUNDLE_BYTES = 1024 * 1024


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def read_payloads():
    schema = json.loads((ROOT / "schema.json").read_text(encoding="utf-8"),
                        object_pairs_hook=unique_object)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    files = sorted((ROOT / "payloads").glob("*.json"))
    if not 1 <= len(files) <= MAX_PAYLOADS:
        raise ValueError(f"expected between 1 and {MAX_PAYLOADS} payload files")

    payloads = []
    errors = []
    for path in files:
        relative = path.relative_to(ROOT)
        try:
            if path.stat().st_size > MAX_PAYLOAD_BYTES:
                raise ValueError(f"file exceeds {MAX_PAYLOAD_BYTES} bytes")
            payload = json.loads(path.read_text(encoding="utf-8"),
                                 object_pairs_hook=unique_object)
            violations = sorted(validator.iter_errors(payload), key=lambda error: error.json_path)
            if violations:
                errors.extend(f"{relative} {error.json_path}: {error.message}"
                              for error in violations)
                continue
            if type(payload["schema_version"]) is not int:
                raise ValueError("schema_version must use an integer JSON token")
            if payload["id"] != path.stem:
                raise ValueError("payload id must match its filename")
            payloads.append(payload)
        except (OSError, ValueError) as error:
            errors.append(f"{relative}: {error}")
    if errors:
        raise ValueError("\n".join(errors))
    return payloads


def main():
    try:
        payloads = read_payloads()
    except (OSError, SchemaError, ValueError) as error:
        print(f"Validation failed\n{error}", file=sys.stderr)
        return 1
    print(f"OK: {len(payloads)} payload(s) validated against schema.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
