# Missing and unavailable data

This repository preserves the export exactly rather than inventing answers that were not returned.

- **485 rooms** returned no task payload and therefore have metadata-only writeup stubs.
- **34 answer-required questions** had no historical submission in otherwise returned task data.
- **6 rooms** had answer-required questions but zero recovered submissions.
- **2 rooms** had a mixture of recovered and missing submissions.

## Answer-required rooms with zero recovered submissions

| Room | Code | Required questions |
|---|---|---:|
| Offensive Security Intro | `offensivesecurityintro` | 4 |
| Linux Fundamentals Part 1 | `linuxfundamentalspart1` | 8 |
| Defensive Security Intro | `defensivesecurityintro` | 4 |
| Offensive Security Intro | `offensivesecurityintrokK` | 4 |
| Defensive Security Intro | `defensivesecurityintroqW` | 4 |
| Search Skills | `searchskills` | 5 |

## Partially missing submissions

| Room | Code | Required | Recovered | Missing |
|---|---|---:|---:|---:|
| Nmap Live Host Discovery | `nmap01` | 20 | 16 | 4 |
| The Building Blocks of AI | `aimlsecuritythreats` | 13 | 12 | 1 |

The generator intentionally marks these entries as missing rather than guessing or importing answers from third-party writeups.
