#!/usr/bin/env python3
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rooms = json.loads((ROOT / "data" / "rooms.json").read_text(encoding="utf-8"))
errors = []
seen = set()
for room in rooms:
    code = room.get("code")
    if code in seen:
        errors.append(f"duplicate room code: {code}")
    seen.add(code)
    p = ROOT / room["writeup"]
    if not p.exists():
        errors.append(f"missing writeup: {room['writeup']}")

expected = 1184
if len(rooms) != expected:
    errors.append(f"expected {expected} rooms, found {len(rooms)}")

if errors:
    print("Validation failed:")
    for e in errors:
        print(" -", e)
    raise SystemExit(1)
print(f"OK: {len(rooms)} rooms; all writeup paths exist; room codes are unique.")
