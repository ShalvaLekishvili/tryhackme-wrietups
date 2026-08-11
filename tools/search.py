#!/usr/bin/env python3
import argparse, csv, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "answers.csv"

def main():
    p = argparse.ArgumentParser(description="Search the local TryHackMe writeups archive")
    p.add_argument("query", help="text to search for")
    p.add_argument("--difficulty", choices=["easy","medium","hard","insane","info"])
    p.add_argument("--room", help="room code filter")
    p.add_argument("--limit", type=int, default=50)
    a = p.parse_args()
    needle = a.query.casefold()
    found = 0
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f)
        for row in rows:
            difficulty = (row.get("difficulty") or "").casefold()
            code = (row.get("room_code") or "").casefold()
            if a.difficulty and difficulty != a.difficulty:
                continue
            if a.room and code != a.room.casefold():
                continue
            hay = " ".join(str(v or "") for v in row.values()).casefold()
            if needle not in hay:
                continue
            found += 1
            print(f"[{row.get('room_title','')} / {row.get('room_code','')}] Task {row.get('task_number','')} Q{row.get('question_number','')}")
            print(f"Q: {row.get('question','')}")
            answer = row.get('answer','')
            print(f"A: {answer if answer else '[no submitted answer]'}")
            if row.get('hint'):
                print(f"Hint: {row.get('hint')}")
            print("-" * 72)
            if found >= a.limit:
                break
    print(f"Matches shown: {found}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
