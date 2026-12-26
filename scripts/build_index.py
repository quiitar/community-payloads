#!/usr/bin/env python3
"""Build the deterministic index.json catalog from payloads/."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAYLOADS_DIR = ROOT / "payloads"
INDEX_PATH = ROOT / "index.json"

INDEX_FIELDS = (
    "id",
    "name",
    "author",
    "version",
    "deeplink_schemes",
    "dpi_preset_ref",
)


def main() -> int:
    entries = []
    for path in sorted(PAYLOADS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        entry = {key: data[key] for key in INDEX_FIELDS}
        entry["path"] = path.relative_to(ROOT).as_posix()
        entries.append(entry)

    entries.sort(key=lambda item: item["id"])
    index = {
        "schema_version": 1,
        "payloads": entries,
    }
    INDEX_PATH.write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {INDEX_PATH.relative_to(ROOT)} with {len(entries)} payload(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
