# Day 2 — Python for AI

**Status: fully complete.**

## Covered
- Core data types, `collections` module, control flow/functions, f-strings/comprehensions, OOP, modules, File I/O/JSON, exceptions, type hints → `01_TOPICS/01_python/`
- ⭐ **Pydantic v2 — full 19-item depth**: `BaseModel`, type coercion, required/optional fields, `Field()` full parameter table, special validated types (`EmailStr`/`AnyUrl`/`SecretStr`), `List`/`Dict`, `Annotated`, `@field_validator`/`@model_validator` (all modes), `@computed_field`, nested models, serialization deep-dive, `ConfigDict`, v1-vs-v2 naming, discriminated unions, `model_json_schema()`, `TypeAdapter`
- **`logging` module — full 8-item depth**: why not `print()`, levels, `basicConfig()` vs `getLogger(__name__)`, level filtering, handlers + `Formatter`, exception logging, propagation, `RotatingFileHandler`
- **`argparse`**: positional vs optional args, `required=`, `choices=`, `action="store_true"`, `nargs=`
- **Decorators — full 7-concept depth** (not "read-level" as originally scoped): first-class functions, closures, `@decorator` syntax, `*args`/`**kwargs` in the wrapper, `functools.wraps`, decorator factories, stacking multiple decorators — plus a consolidated "putting it all together" recap
- **`os.getenv`**: safe env-var reading, `.env`/`python-dotenv` pattern
- **Build**: Contact Book CLI — combined all of the above into one real working program

## Real mistakes made and fixed (today)
16 real bugs hit and fixed live while building the Contact Book CLI — full list in `01_TOPICS/01_python/4_drills.md` ("Mistakes 3–18") and `1_theory.md` §19 / `3_examples.md` example 85. Highlights:
- `def Contact(BaseModel):` instead of `class Contact(BaseModel):`
- Logger built and formatted but never attached (`logger.addHandler(...)` missing)
- `%(fileno)s` in a `Formatter` string — not a real attribute, only crashes when logging actually runs
- `json.load()` vs `json.loads()` and `json.dump()` vs `json.dumps()` confusion, both directions
- `.toLower()` and `.contains()` — JavaScript/Java method names that don't exist in Python
- A false alarm (duplicate "Miraan" in output) that turned out to be real duplicate test data, not a bug — the lesson: check the data before assuming the code is broken

## Plan/process changes made today
- Saved several new standing feedback memories: build exhaustive upfront lists without needing reminders, filter topic scope by "does an intermediate AI engineer need this," explain all modes/variants of a concept together, preempt natural follow-up questions, a confirmed explanation style template (question-framed, misconception-correcting), and consolidate dense multi-concept topics with a final recap section.
- Set up Black (Python) and the built-in VS Code JSON formatter, with format-on-save configured in `.vscode/settings.json`.

## Where everything lives
- `01_TOPICS/01_python/` — all 8 files, fully written (1_theory.md: 350 fence-balanced lines of code blocks across 19 sections; 3_examples.md: 85 worked examples; 4_drills.md: Live Practice Log + a 15-item drill set with one 💥 break-it-on-purpose drill)
- `03_PROJECTS/pass1/day02_contact_book/` — `contacts.py`, `contacts.json`, `README.md`
- `05_REVISION/flashcards_all.md` — Day 2 section added (44 new cards, 88 cumulative)
- `00_PLAN/SKILLS_CHECKLIST.md` — all Day 2 boxes checked (except the deferred L2 Day-36 item); progress now 2/19 topics
- `00_PLAN/PROGRESS.md` — Day 2 row filled in, confidence 4, honest note on scope overrun

## Not yet done
Live "answered aloud" interview-Q&A drilling (the 18 written Q&A in `5_interview_qa.md` haven't been drilled out loud) — carried forward into Day 3's revision block rather than blocking Day 2's close-out.
