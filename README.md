<div align="center">

<img src="./assets/archive-command-center.svg" alt="TryHackMe Knowledge Archive command center banner" width="100%">

<br>

<a href="https://tryhwme.netlify.app/">
  <img src="https://img.shields.io/badge/OPEN_LIVE_ARCHIVE-0B1220?style=for-the-badge&logo=vercel&logoColor=78AEFC" alt="Open live archive">
</a>
<a href="./INDEX.md">
  <img src="https://img.shields.io/badge/BROWSE_ROOM_INDEX-0B1220?style=for-the-badge&logo=readthedocs&logoColor=77D6AD" alt="Browse room index">
</a>
<a href="https://tryhackme.com/p/ShalvaLekishvili">
  <img src="https://img.shields.io/badge/TRYHACKME_PROFILE-0B1220?style=for-the-badge&logo=tryhackme&logoColor=F4F7FB" alt="TryHackMe profile">
</a>

<br><br>

![Rooms](https://img.shields.io/badge/ROOMS-1%2C184-17263A?style=flat-square&labelColor=080C13&color=4D91F5)
![Questions](https://img.shields.io/badge/QUESTIONS-10%2C883-17263A?style=flat-square&labelColor=080C13&color=4D91F5)
![Answers](https://img.shields.io/badge/ANSWERS-9%2C289-17263A?style=flat-square&labelColor=080C13&color=77D6AD)
![Recovery](https://img.shields.io/badge/RECOVERY-99.77%25-17263A?style=flat-square&labelColor=080C13&color=77D6AD)
![Collector errors](https://img.shields.io/badge/COLLECTOR_ERRORS-0-17263A?style=flat-square&labelColor=080C13&color=77D6AD)

**A normalized, searchable knowledge base built from Shalva Lekishvili's completed TryHackMe journey.**

</div>

> [!CAUTION]
> **Spoiler boundary:** this repository contains direct answers, flags, hints, and completed-room records. Use it for revision and evidence-backed study—not to bypass learning objectives.

## Command center

<table>
<tr>
<td width="25%" valign="top">

### 🌐 Live archive

Fast browser search across room metadata, questions, hints, and archived submissions.

[Launch archive →](https://tryhwme.netlify.app/)

</td>
<td width="25%" valign="top">

### 🗂️ Room index

Alphabetical navigation across all **1,184** completed-room records.

[Browse index →](./INDEX.md)

</td>
<td width="25%" valign="top">

### 📊 Data quality

Coverage, difficulty distribution, recovery state, and transparent gaps.

[View statistics →](./docs/STATS.md)

</td>
<td width="25%" valign="top">

### 🛡️ Provenance

Missing data remains marked. No guessed answers or third-party enrichment.

[Inspect gaps →](./docs/MISSING-DATA.md)

</td>
</tr>
</table>

## Archive intelligence

| Signal | Current snapshot | What it represents |
|---|---:|---|
| Completed rooms | **1,184** | Full completed-room catalog |
| Rooms with task/Q&A data | **1,084** | Records containing usable question payloads |
| Metadata-only rooms | **100** | Rooms preserved without fabricated task content |
| Questions indexed | **10,883** | Searchable questions across recovered tasks |
| Archived answers | **9,289** | Historical submissions available for review |
| Correct answers with retained validation | **6,414** | Answers whose validation state survived export |
| No-answer-needed prompts | **1,573** | Informational completion steps |
| Missing required submissions | **21** | Explicitly exposed source gaps |
| Recovery of available required answers | **99.77%** | Answer coverage where Q&A data exists |
| Collector errors | **0** | Export completed without collector failures |

## Knowledge pipeline

```mermaid
flowchart LR
    A["Authorized personal archive"] --> B["Normalize metadata & Q&A"]
    B --> C["Markdown room records"]
    B --> D["CSV + JSON datasets"]
    C --> E["GitHub room index"]
    D --> F["Browser & terminal search"]
    E --> G["Study / revision / evidence"]
    F --> G
```

The pipeline is intentionally deterministic: source data is normalized, missing fields stay visible, and the repository never invents technical steps or answers.

## Browse by difficulty

| Track | Rooms | Focus | Explore |
|---|---:|---|---|
| 🟢 Easy | **551** | Fundamentals, guided exploitation, entry-level analysis | [Open filtered archive](https://tryhwme.netlify.app/?difficulty=easy) |
| 🔵 Medium | **486** | Applied attack/defense workflows and deeper investigation | [Open filtered archive](https://tryhwme.netlify.app/?difficulty=medium) |
| 🔴 Hard | **106** | Advanced exploitation, forensics, detection, and adversary tradecraft | [Open filtered archive](https://tryhwme.netlify.app/?difficulty=hard) |
| 🟣 Insane | **8** | High-complexity multi-stage challenges | [Open filtered archive](https://tryhwme.netlify.app/?difficulty=insane) |
| ⚪ Info | **33** | Reference, orientation, and platform knowledge | [Open filtered archive](https://tryhwme.netlify.app/?difficulty=info) |

## Record design

Every normalized room record follows the same evidence-oriented structure:

<table>
<tr>
<td width="50%" valign="top">

### Identity & context

- canonical room title and code;
- difficulty and room type;
- source URL and access state;
- complete, recovered, partial, or metadata-only status.

</td>
<td width="50%" valign="top">

### Tasks & evidence

- available task descriptions;
- normalized questions and hints;
- expected answer formats;
- spoiler-safe archived submissions;
- explicit provenance for legacy recovery.

</td>
</tr>
</table>

### Data-state model

| State | Meaning | Repository behavior |
|---|---|---|
| **Complete Q&A** | Current export retained task and question data | Render all available task/question records |
| **Legacy recovered** | Q&A survived in an earlier personal export | Label provenance and avoid claiming current validation |
| **Partial** | Some required submissions are unavailable | Preserve available evidence and mark each gap |
| **Metadata only** | No task payload was returned | Keep the room record; never fabricate content |

## Repository map

```text
tryhackme-wrietups/
├── README.md                       # command-center overview
├── INDEX.md                        # complete room catalog
├── assets/
│   └── archive-command-center.svg  # README visual system
├── writeups/
│   ├── easy/
│   ├── medium/
│   ├── hard/
│   ├── insane/
│   └── info/
├── data/
│   ├── answers.csv                 # flat searchable Q&A dataset
│   └── rooms.json                  # normalized room metadata
├── docs/
│   ├── index.html                  # dependency-free search interface
│   ├── search-index.json
│   ├── STATS.md
│   └── MISSING-DATA.md
└── tools/
    ├── search.py
    ├── validate.py
    └── inspect_archive.py
```

## Search from the terminal

```bash
python3 tools/search.py kerberos
python3 tools/search.py "SQL injection"
python3 tools/search.py --difficulty hard flag
python3 tools/search.py --room mrrobot key
```

The search tool reads the repository dataset locally and does not contact TryHackMe.

## Integrity controls

```bash
python3 tools/validate.py
```

Validation checks room-code uniqueness, declared writeup paths, archive counts, and generated-file consistency.

> [!NOTE]
> The archive is generated from the account owner's authorized completed-room data. It does not scrape third-party writeups, fill missing answers from the internet, or silently convert absent data into invented content.

## Responsible use

This repository is for personal study, revision, technical documentation, and demonstrating completed learning work. Direct answers and flags should be treated as spoilers. Authentication secrets, session cookies, VPN profiles, and bearer tokens must never be committed.

## Disclaimer

This is an unofficial personal archive and is **not affiliated with or endorsed by TryHackMe**. Room names and platform-authored material remain the property of their respective owners.

<div align="center">

---

**Maintained by [Shalva Lekishvili](https://github.com/ShalvaLekishvili)**  
Security Engineering · SOC Analysis · Penetration Testing

</div>
