<div align="center">

# TryHackMe Writeups Archive

**Searchable personal archive of completed TryHackMe rooms, recovered questions, and submitted answers.**

![Rooms](https://img.shields.io/badge/completed_rooms-1184-1f2937)
![Answers](https://img.shields.io/badge/recovered_answers-6414-16a34a)
![Questions](https://img.shields.io/badge/questions-8021-2563eb)
![Errors](https://img.shields.io/badge/collector_errors-0-16a34a)

> **Spoiler warning:** this repository contains direct answers and flags from completed rooms.

</div>

## Overview

This repository was generated from a completed-room export and is designed as a **personal study/reference archive** rather than a collection of invented walkthroughs. Where the export contains task questions and historical submissions, they are preserved as structured Markdown. Where TryHackMe returned no task payload, the room is retained as a metadata-only stub instead of fabricating content.

### Archive snapshot

| Metric | Value |
|---|---:|
| Completed rooms | **1,184** |
| Rooms with recovered task data | **699** |
| Metadata-only rooms | **485** |
| Questions | **8,021** |
| Submitted answers | **6,414** |
| No-answer-needed | **1,573** |
| Missing required submissions | **34** |
| Recovery rate for available required questions | **99.47%** |

## Repository layout

```text
tryhackme-writeups/
├── README.md
├── INDEX.md                      # all 1,184 rooms
├── writeups/
│   ├── easy/
│   ├── medium/
│   ├── hard/
│   ├── insane/
│   ├── info/
│   └── unknown/
├── data/
│   ├── answers.csv               # flat searchable export
│   └── rooms.json                # room metadata + recovery status
├── docs/
│   ├── index.html                # optional GitHub Pages search UI
│   ├── search-index.json
│   ├── STATS.md
│   └── MISSING-DATA.md
├── tools/
│   ├── search.py                 # terminal search
│   ├── validate.py               # repository integrity checks
│   └── inspect_archive.py         # inspect/validate a future raw export
└── .github/workflows/validate.yml
```

## Browse

- [All rooms](INDEX.md)
- [Easy rooms](writeups/easy/README.md)
- [Medium rooms](writeups/medium/README.md)
- [Hard rooms](writeups/hard/README.md)
- [Insane rooms](writeups/insane/README.md)
- [Informational rooms](writeups/info/README.md)
- [Archive statistics](docs/STATS.md)
- [Missing/unavailable data](docs/MISSING-DATA.md)

## Search from the terminal

```bash
python3 tools/search.py kerberos
python3 tools/search.py "SQL injection"
python3 tools/search.py --difficulty hard flag
python3 tools/search.py --room mrrobot key
```

The search utility reads `data/answers.csv` locally and does not make requests to TryHackMe.

## GitHub Pages search UI

The `docs/` directory contains a dependency-free browser search interface. To publish it:

1. Open **Settings → Pages** in the GitHub repository.
2. Choose **Deploy from a branch**.
3. Select the main branch and `/docs` folder.
4. Save.

The page supports full-text search and filtering by difficulty/type, and runs entirely client-side.

## Upload to GitHub

See [UPLOAD.md](UPLOAD.md) for both GitHub CLI and standard `git` push instructions. Because this archive contains spoilers and flags, **private visibility is the safer default** unless you intentionally want to publish the answers.

## Data integrity

The source export reported **0 collector errors** and **6,414 correct historical submissions**. The generator does not fill missing answers from the internet or third-party writeups. See [MISSING-DATA.md](docs/MISSING-DATA.md) for the exact gaps.

Run validation at any time:

```bash
python3 tools/validate.py
```

## Responsible use

This archive is intended for personal learning, revision, and documenting rooms already completed by the account owner. It contains spoilers. Consider keeping the repository private if you do not want to publish room answers or flags publicly.

## Disclaimer

This is an unofficial personal archive and is **not affiliated with or endorsed by TryHackMe**. Room names, prompts, and other platform-authored material remain the property of their respective owners. No third-party answers were scraped or added by the generator.
