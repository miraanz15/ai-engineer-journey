# Contact Book CLI

A command-line contact book, built as Day 2's project — proves Python fundamentals, Pydantic v2, `argparse`, and `logging` working together in one real program.

## What it does

Manages a list of contacts (name, phone, optional email), persisted to a JSON file between runs. Supports four commands: `add`, `list`, `delete`, `search`.

## How to run it

```bash
python3 contacts.py add --name Miraan --phone 9876543210 --email miraan@test.com
python3 contacts.py add --name Amy --phone 1234567890
python3 contacts.py list
python3 contacts.py search --query mir
python3 contacts.py delete --name Amy
python3 contacts.py list
python3 contacts.py add --name Bad --phone 123 --email "not-an-email"
```

Optionally set `CONTACTS_FILE` as an environment variable to use a different storage file instead of the default `contacts.json`.

## What it proves

- **`argparse`** — a required positional `action` (`choices=["add","list","delete","search"]`) plus optional `--name`/`--phone`/`--email`/`--query` flags, dispatched to separate functions.
- **Pydantic v2** — a `Contact(BaseModel)` validates every new contact (including `EmailStr` format checking) before it's ever saved; invalid input is rejected cleanly via `ValidationError`, no crash.
- **JSON file I/O** — contacts persist across runs using `json.load()`/`json.dump()` on an open file, with `FileNotFoundError` handled for the very first run.
- **`logging`** — every add/delete action is logged via a configured `Logger` + `StreamHandler` + `Formatter`, instead of relying on `print()` alone.
- **`os.getenv`** — the storage file path is configurable via an environment variable, defaulting sensibly if unset.

## What I'd do differently

- Add a check in `add_contact()` to prevent two contacts with the exact same name, rather than silently allowing duplicates (discovered this gap live, when a duplicate name from testing — not a bug — looked like one at first).
- Use `argparse` subcommands (`add_subparsers()`) instead of a single `action` positional with `choices=`, so each command could have its own distinct required/optional arguments (e.g. `search` shouldn't even show a `--phone` option) — not covered yet in the plan, a natural next step.
- Add a `RotatingFileHandler` for the log output instead of just a `StreamHandler`, so the program's own action history persists across runs too, not just the contact data.

## Real bugs hit and fixed while building this

Full list (16 real mistakes, each with what was typed, what was actually wrong, and the fix) lives in `01_TOPICS/01_python/4_drills.md` under "Mistakes 3–18," and the complete annotated code + verified test run is in `01_TOPICS/01_python/3_examples.md` (example 85) and `01_TOPICS/01_python/1_theory.md` (section 19).
