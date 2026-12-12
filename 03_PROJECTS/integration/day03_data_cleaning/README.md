# Data Cleaning Tool

Day 3's integration project — proves Day 1 (Git/workflow habits) and Day 2 (Python, Pydantic v2, argparse, logging, JSON file I/O) skills combine into one real tool, rather than staying isolated per-topic.

## What it does

Reads a messy JSON file of records (missing fields, extra whitespace, inconsistent casing, exact duplicates), cleans what can be fixed automatically, validates every record against a Pydantic model, and writes a cleaned JSON file. Invalid records are flagged (kept, marked `"_invalid": true`) by default, or dropped entirely with `--strict`.

## How to run it

```bash
python3 day03_data_cleaning.py messy_data.json cleaned.json
python3 day03_data_cleaning.py messy_data.json cleaned_strict.json --strict
```

## What it proves

- **Pydantic v2** — a `CleanRecord(BaseModel)` with `Field(min_length=1)` on `name` and `EmailStr` on `email` validates every record; `ValidationError` is caught and handled gracefully, never crashing the program.
- **Cleaning logic before validation** — whitespace stripped, email lowercased, in `clean_record()`, applied BEFORE the Pydantic check runs.
- **Exact-duplicate detection via `json.dumps(record, sort_keys=True)`** — converts a whole dict into one comparable string (key order never affects the result), used as the membership-check key in a `set()`. This specifically avoids the bug of matching on just ONE field (e.g. two different people sharing the same age) — only a full, all-fields match counts as a duplicate.
- **`argparse`** — input/output file paths plus a `--strict` boolean flag (`action="store_true"`) controlling flag-vs-drop behavior for invalid records.
- **`logging`** — every invalid record and the final summary are logged, not printed directly.
- **JSON file I/O** — `json.load()`/`json.dump(..., indent=2)`, same pattern as Day 2's Contact Book CLI.

## What I'd do differently

- `clean_record()` crashes with `AttributeError` if `"name"` is missing entirely (not just empty) — `raw.get("name").strip()` would call `.strip()` on `None`. Not exercised by `messy_data.json` (every record has a `name` key, even if empty), but a real gap for a more varied dataset.
- Could add a `--report` flag to write a separate `report.json` summarizing exactly which records were flagged/dropped and why, instead of relying on scrolling through log lines.
- `remove_duplicates()` only catches EXACT duplicates. A more realistic cleaning tool would also flag "fuzzy" duplicates (e.g. same email, slightly different name spelling) — a genuinely harder problem, left out of this scope on purpose.

## Real bugs hit and fixed while building this

- `from typing import Optional, Field` — `Field` doesn't exist in `typing`, it's a Pydantic import. Fixed by moving it to the `pydantic` import line.
- `open("path", "r")` / `open("path", "w")` — hardcoded the literal string `"path"` instead of using the actual `path` parameter (same mistake category as Day 2's `CONTACTS_FILE` bug).
- `f.write(records, indent=2)` — `.write()` takes one string argument only, no `indent=`; also `records` is a list, not a string. Fixed to `json.dump(records, f, indent=2)`.
- `json.dump(records, path, indent=2)` — passed the filename string instead of the open file object `f`.
- `clean_record()` written with a `for data in raw:` loop, treating a SINGLE record dict as if it were a list of records — iterating a dict gives its KEYS, not sub-records, causing `TypeError: string indices must be integers`. Fixed by working directly on `raw` with no loop.
- `if raw["email"]:` crashed with `KeyError` on a record missing the `"email"` key entirely — fixed with `"email" in raw` first.
- `remove_duplicates()` first attempt matched on name/age/email SEPARATELY with `or` logic — meaning two genuinely different records sharing even ONE field (e.g. the same age, nothing else matching) would be wrongly treated as duplicates. Fixed by comparing the WHOLE record as one string via `json.dumps(record, sort_keys=True)`.
- Missing `sort_keys=True` initially — without it, two logically-identical records built with keys in a different order would produce different strings and wrongly NOT be recognized as duplicates.
- Unnecessary `json.loads(record_string)` to rebuild a dict that was already available as `record` — simplified to just append `record` directly.
