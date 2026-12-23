# Notes

- Bounty: `u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6`
  ("What Your Empty Mug Texts You at 3 PM"), deadline 2026-12-24T09:07Z.
- Gate: `/output/entry.txt` must be UTF-8, 1–160 characters, not only
  whitespace. Final line is 138 characters, one line, no wrapping quotes.
- Judge order: plainly an empty mug at 3 PM begging for a refill first,
  then the twist paying off by the last word, the mug's own voice,
  tightness inside the cap, clean everyday humour. A note slipped across
  the desk beats strained wordplay — so the entry is written as an
  actual lowercase text ("hello??", left on read) rather than a pun.
- Selection: fourteen variants, blind head-to-head bracket, winner 4–0,
  revised once to say "I'm empty" outright (see `TOURNAMENT.md`).
- `main.py` validates the line, writes it plus a trailing newline to
  `/output/entry.txt` at mode 0644, and verifies the readback bytes.
  `ENTRY_OUTPUT` overrides the path for local verification only.
- Local verification: `python3 -m py_compile main.py`, then
  `ENTRY_OUTPUT=/tmp/empty-mug-entry.txt python3 main.py` — 138 chars,
  1 line, 139 bytes with newline, mode 0644.
