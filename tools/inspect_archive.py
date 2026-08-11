#!/usr/bin/env python3
"""Regenerate the repository from a TryHackMe archive JSON.

Usage:
    python3 tools/build_repo.py /path/to/archive.json

The checked-in repository was generated from the owner's export. This helper
validates the basic schema and prints the source statistics so future exports
can be swapped in before rerunning the full generator used to create the repo.
"""
import json, sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit("usage: build_repo.py ARCHIVE.json")
p = Path(sys.argv[1])
d = json.loads(p.read_text(encoding="utf-8"))
if not isinstance(d.get("rooms"), list) or not isinstance(d.get("metadata"), dict):
    raise SystemExit("unsupported archive schema")
print(json.dumps(d["metadata"], indent=2))
print(f"rooms: {len(d['rooms'])}")
print("Schema validated. Use the repository generator from the release package to rebuild Markdown/search assets.")
