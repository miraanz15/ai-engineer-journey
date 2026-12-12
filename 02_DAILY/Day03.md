# Day 3 — Review + Integration 1 + Mock #1

**Status: integration project complete; revision skipped by choice; mock interview not yet done.**

## Covered
- **Integration project — Data Cleaning Tool** → `03_PROJECTS/integration/day03_data_cleaning/`. Combines Day 2's Pydantic v2 + `argparse` + `logging` + JSON file I/O with a genuinely new technique: whole-record deduplication via `json.dumps(record, sort_keys=True)`, documented as a new topic item → `01_TOPICS/01_python/1_theory.md` §20, `3_examples.md` example 86.
- Re-explained `if __name__ == "__main__":` fully from scratch (already documented in §12, but revisited live with a new real-world tie-in to testing/importability), per rule 2b.
- Set up Black formatter + VS Code auto-format-on-save for both Python and JSON files, system-wide for the repo.
- Diagnosed and fixed a real machine slowdown (RAM exhaustion from long-running VS Code — swap usage dropped from 2GB to 101MB after a restart), with practical habits going forward (daily restarts, fewer simultaneous windows/extensions).

## Real mistakes made and fixed (today)
9 real bugs hit and fixed live while building the Data Cleaning Tool — full list in `01_TOPICS/01_python/4_drills.md` ("Mistakes 19–27") and `1_theory.md` §20 / `3_examples.md` example 86. Highlights:
- `from typing import Optional, Field` — `Field` is a Pydantic import, not a `typing` one.
- `clean_record()` written with a `for data in raw:` loop, mistakenly treating a single record dict as if it were a list of records.
- The duplicate-detection logic's first version matched on individual fields (`name`/`age`/`email` separately, combined with `or`) instead of the WHOLE record — this would have wrongly flagged two different people as duplicates just for sharing one coincidental field (e.g. the same age). Caught with a concrete counter-example (a hypothetical "Frank Owens" sharing Cara Lee's age) before it became a real bug, then fixed using `json.dumps(record, sort_keys=True)` to compare whole records as single strings.

## Plan/process notes
- Revision pass skipped at Miraan's explicit request — full cumulative revision (88 cards) still outstanding, not done today.
- Mock Interview #1 (focus: Python · Git) not yet done — still open, to be scheduled.
- Scope decision made together before building: input format (JSON, not CSV — stays within already-taught tools), invalid-record handling (flag-by-default + `--strict` to drop), and project location (`03_PROJECTS/integration/`, matching the folder map's distinction between `pass1/` single-topic builds and `integration/` multi-day projects).

## Where everything lives
- `03_PROJECTS/integration/day03_data_cleaning/` — `day03_data_cleaning.py`, `messy_data.json`, `cleaned.json`, `cleaned_strict.json`, `README.md`
- `01_TOPICS/01_python/1_theory.md` §20, `3_examples.md` example 86, `4_drills.md` Mistakes 19–27
- `00_PLAN/SKILLS_CHECKLIST.md` — D3 checked
- `00_PLAN/PROGRESS.md` — Day 3 row filled in, confidence 4, honest note on what's still open

## Not yet done
- Full cumulative revision pass (88 cards, Day 1 + Day 2) — skipped today, carried forward.
- Mock Interview #1 (Python · Git) — not yet done.
- Live "answered aloud" interview-Q&A drilling from Day 2 — still carried forward too.
