#!/usr/bin/env python3
"""Build a deterministic, self-contained catalog from validated payloads."""

import argparse
import json
import sys
from pathlib import Path

from jsonschema.exceptions import SchemaError

from validate import MAX_BUNDLE_BYTES, ROOT, read_payloads


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "bundle.json")
    output = parser.parse_args().output
    try:
        catalog = {"schema_version": 1, "payloads": read_payloads()}
        bundle = (json.dumps(catalog, ensure_ascii=False, indent=2) + "\n").encode()
        if len(bundle) > MAX_BUNDLE_BYTES:
            raise ValueError(f"catalog exceeds {MAX_BUNDLE_BYTES} bytes")
        output.write_bytes(bundle)
    except (OSError, SchemaError, ValueError) as error:
        print(f"Build failed\n{error}", file=sys.stderr)
        return 1
    print(f"Wrote {output} with {len(catalog['payloads'])} payload(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
