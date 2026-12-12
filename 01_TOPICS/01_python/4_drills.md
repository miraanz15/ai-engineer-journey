# Python for AI — Practice Drills

> Exercises with solutions. Always includes one 'break it on purpose' drill.
> Live Practice Log — real mistakes made during the session, captured as they happened.

---

## Live Practice Log

### Mistake 1 — mismatched bracket type
**What was typed:**
```python
print(d.get("c",0}
```
**Error:**
```
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
```
**Why it happened:** `}` (curly brace) was used to close something opened with `(` (round bracket). Python tracks which bracket TYPE opened, and demands the matching type to close it — `(` must close with `)`, `{` must close with `}`, `[` must close with `]`. Mixing types, even if the bracket "looks similar," is always a `SyntaxError`.

**Simple version:** every door has its own matching key. You cannot open a round-bracket door and then lock it with a curly-brace key.
**Technical version (interview angle):** always count bracket TYPES, not just counts, when debugging a `SyntaxError` — Python's parser is strict about matching, not just balancing.

### Mistake 2 — missing closing parenthesis, misleading error message
**What was typed:**
```python
print(d.get("c",0)
```
**Error:**
```
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```
**Why it happened:** there are two opening `(` here — one for `print(` and one for `.get(` — but only one closing `)`, which closed `.get(...)`. The outer `print(...)` call was never closed.
**The real lesson:** Python's suggested fix ("Perhaps you forgot a comma?") was NOT the actual problem. The real fix was adding the missing closing `)`. **Interview-relevant takeaway:** Python's error messages are a hint, not a guaranteed diagnosis — always manually count opening vs closing brackets first before trusting the suggested fix.

**Corrected code that ran successfully:**
```python
d = {"a": 1, "b": 2}
print(d.get("c", 0))
print(d["c"])
```
**Real output:**
```
0
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'c'
```
Confirms: `.get(key, default)` never crashes on a missing key, direct indexing `d[key]` always crashes with `KeyError` on a missing key.

### Mistakes 3–18 — building the Contact Book CLI (Day 2 project, 03_PROJECTS/pass1/day02_contact_book/contacts.py)

Sixteen real bugs hit and fixed while building this, in order. Full code and verified output live in `3_examples.md` example 85 and `1_theory.md` section 19 — this log keeps just the mistake-and-fix pairs for fast recall.

| # | What was typed | What's actually wrong | The fix |
|---|---|---|---|
| 3 | `def Contact(BaseModel):` | `def` defines a function, not a class — nothing to do with Pydantic inheritance | `class Contact(BaseModel):` |
| 4 | `stream_handler` built + formatted, but never attached | logger had zero real handlers, would silently fall back to the "handler of last resort" | add `logger.addHandler(stream_handler)` |
| 5 | `%(fileno)s` in the `Formatter` string | not a real `LogRecord` attribute — only surfaces as `KeyError` once logging actually runs | use `%(lineno)d` (line NUMBER) |
| 6 | confusing the env-var name string, the default value, and the Python variable, all named similarly | three separate things, related only by naming convention | keep them mentally separate: `os.getenv("CONTACTS_FILE", "contacts.json")` → stored in variable `CONTACTS_FILE` |
| 7 | `CONTACTS_FILE.json.loads()` | a filename STRING has no `.json` attribute | `open()` the file first, then parse |
| 8 | `open("contacts.json", ...)` hardcoded | defeats the point of `os.getenv`'s configurability | use the `CONTACTS_FILE` variable |
| 9 | no `FileNotFoundError` handling | crashes on the very first run, before any file exists | `try`/`except FileNotFoundError: return []` |
| 10 | `contacts.json.load()`, then `json.load(contacts)` | string has no `.json` attr; then passed a STRING to a function wanting a FILE OBJECT | `json.load(f)` (file) or `json.loads(contacts)` (string) — never mixed |
| 11 | `json.dump(contacts)`, then `data = json.dump(contacts, f); f.write(data)` | missing the file arg; then combined two functions that don't combine — `dump()` already writes and returns `None` | pick ONE: `json.dump(contacts, f)` OR `f.write(json.dumps(contacts))` |
| 12 | `json.dump(contacts, CONTACTS_FILE)` | passed the filename STRING instead of the open file object `f` | `json.dump(contacts, f)` |
| 13 | `json.model_dump(new_contact)` | `model_dump` is a METHOD on the instance, not a function in the `json` module | `new_contact.model_dump()` |
| 14 | `contact.name` | `load_contacts()` returns plain DICTS, not `Contact` objects — dicts need bracket/`.get()` access | `contact.get("name")` |
| 15 | `new_contacts = {}` | a dict has no `.append()` method | `new_contacts = []` |
| 16 | `.toLower()`, `.contains()` | JavaScript/Java method names — don't exist in Python | `.lower()`, and the `in` keyword (`x in y`) for substring checks |
| 17 | `contact.get("query")`, `args.name` inside `search_contacts` | confused the search term (`args.query`) with a non-existent `"query"` key, and with an unrelated flag (`args.name`) | `args.query.lower() in contact.get("name").lower()` |
| 18 | *(false alarm, not a real bug)* "Miraan" appeared twice in output | caused by running `add` twice during testing — the data genuinely had two entries | checked `contacts.json`'s real contents before assuming the code was broken |

### Mistakes 19–27 — building the Data Cleaning Tool (Day 3 integration project, 03_PROJECTS/integration/day03_data_cleaning/)

Full code and verified output live in `3_examples.md` example 86 and `1_theory.md` §20 — this log keeps just the mistake-and-fix pairs.

| # | What was typed | What's actually wrong | The fix |
|---|---|---|---|
| 19 | `from typing import Optional, Field` | `Field` doesn't exist in `typing` — it's a Pydantic import | `from pydantic import ..., Field` |
| 20 | `open("path", "r")` / `open("path", "w")` | hardcoded literal string `"path"` instead of the actual `path` parameter | `open(path, "r")` / `open(path, "w")` |
| 21 | `f.write(records, indent=2)` | `.write()` takes one string argument only, no `indent=`; `records` is a list, not a string | `json.dump(records, f, indent=2)` |
| 22 | `json.dump(records, path, indent=2)` | passed the filename STRING instead of the open file object `f` | `json.dump(records, f, indent=2)` |
| 23 | `clean_record()` written with `for data in raw:` | `raw` is already ONE record (the caller already loops); iterating a dict gives its KEYS, not records — `data["name"]` then crashes with `TypeError: string indices must be integers` | work directly on `raw`, no loop |
| 24 | `if raw["email"]:` | direct indexing crashes with `KeyError` on a record with no `"email"` key at all | `if "email" in raw:` first |
| 25 | duplicate check using `record["name"] in seen_names or record["age"] in seen_ages or ...` | matches on ANY single field — wrongly flags two DIFFERENT people as duplicates if they merely share one coincidental field (e.g. same age) | compare the WHOLE record via `json.dumps(record, sort_keys=True)` |
| 26 | `json.dumps(record)` with no `sort_keys=True` | two logically-identical records with keys in a different order produce different strings, wrongly missed as duplicates | add `sort_keys=True` |
| 27 | `unique_records.append(json.loads(record_string))` | unnecessary — rebuilds a dict that was already available as `record` | `unique_records.append(record)` |

---

## Drill Set — Day 2 (Pydantic, logging, argparse, decorators, os.getenv)

> Read each problem, write/predict your own answer FIRST (on paper or in `practice.py`), THEN check against the solution below the line. Score yourself Easy/OK/Forgot per drill.

### Drill 1 — Pydantic required vs optional
Write a `BaseModel` called `Product` with `name: str` (required), `price: float` (required), `in_stock: bool` with a default of `True`. What happens if you create `Product(name="Pen", price=10)` — does it need `in_stock`?
<details><summary>Solution</summary>

```python
class Product(BaseModel):
    name: str
    price: float
    in_stock: bool = True
```
`Product(name="Pen", price=10)` works fine — `in_stock` is NOT required since it has a default (`True`). Only `name` and `price` are required (no default given).
</details>

### Drill 2 — type coercion
Predict the output: `Product(name="Pen", price="19.99")` — will this raise an error, or work? What will `price`'s actual type be afterward?
<details><summary>Solution</summary>

It works — Pydantic's lax mode coerces the numeric string `"19.99"` into a real `float`. `type(product.price)` is `float`, value `19.99`, not the string `"19.99"`.
</details>

### Drill 3 — `@field_validator` modes
Write a validator on `Product` that strips leading/trailing whitespace from `name` BEFORE the normal type check runs. Which mode do you need, and why?
<details><summary>Solution</summary>

```python
@field_validator("name", mode="before")
@classmethod
def strip_name(cls, v):
    return v.strip()
```
`mode="before"` runs before Pydantic's own type validation, letting you clean/transform the raw input first. `mode="after"` would run too late to affect what gets validated.
</details>

### Drill 4 — serialization with aliases
Given `class User(BaseModel): model_config = ConfigDict(populate_by_name=True); full_name: str = Field(alias="fullName")`, can you construct this with `User(full_name="Amy")`? Can you also use `User(fullName="Amy")`?
<details><summary>Solution</summary>

Both work. `populate_by_name=True` allows construction using the REAL field name (`full_name`) in addition to the alias (`fullName`), which always works regardless of this setting.
</details>

### Drill 5 — logging level filtering
A logger has `.setLevel(logging.ERROR)`. You call `.warning("careful")` and `.critical("boom")`. Which one(s) actually produce output?
<details><summary>Solution</summary>

Only `.critical("boom")`. `WARNING` (30) is below the logger's minimum (`ERROR`=40), so it's dropped; `CRITICAL` (50) is above the minimum, so it passes through.
</details>

### Drill 6 — handler independence
A logger has two handlers: Handler A at level `DEBUG`, Handler B at level `CRITICAL`. A single `logger.error(...)` call is made. Does Handler B process this message?
<details><summary>Solution</summary>

No. `ERROR` (40) is below Handler B's minimum (`CRITICAL`=50), so Handler B independently rejects it — even though Handler A (level `DEBUG`) would accept it. Each handler decides independently; one handler's decision never affects another's.
</details>

### Drill 7 — propagation bug
You see every log message printed TWICE. Your code has `basicConfig()` AND a named logger with its own `addHandler()` call. What's the single-line fix?
<details><summary>Solution</summary>

`logger.propagate = False` — stops the named logger's messages from also reaching root's handler (attached by `basicConfig()`), which was causing the duplicate.
</details>

### Drill 8 — `argparse` required + choices
Write an `argparse` setup for a `--mode` flag that MUST be given, and can only be `"fast"` or `"slow"`.
<details><summary>Solution</summary>

```python
parser.add_argument("--mode", required=True, choices=["fast", "slow"])
```
</details>

### Drill 9 — 💥 break it on purpose: shell globbing
Predict what happens if you run `python3 contacts.py search --query *` with an UNQUOTED `*`, inside a folder that has several files in it. Why does this happen, and how do you fix the command (not the code)?
<details><summary>Solution</summary>

Bash expands the unquoted `*` into every filename in the current directory BEFORE Python runs — `argparse` would receive a pile of filenames as extra unrecognized arguments and error out, exactly like the real bug hit while building the Contact Book CLI. Fix: quote it — `--query "*"`.
</details>

### Drill 10 — closures
```python
def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

c1 = make_counter()
print(c1())
print(c1())
c2 = make_counter()
print(c2())
```
Predict all three outputs. (Note: `nonlocal` is new here — it lets the inner function MODIFY the outer variable, not just read it, which plain closures from today can do without any extra keyword.)
<details><summary>Solution</summary>

`1`, `2`, `1`. `c1` and `c2` are independent closures, each with their OWN separate `count` starting at `0` — `c2`'s first call doesn't see `c1`'s accumulated count.
</details>

### Drill 11 — decorator order
```python
@decorator_x
@decorator_y
def task():
    print("task running")
```
If both decorators print `"X before"`/`"X after"` and `"Y before"`/`"Y after"` around calling the wrapped function, what's the exact 5-line output when `task()` runs?
<details><summary>Solution</summary>

```
X before
Y before
task running
Y after
X after
```
`decorator_y` (closest to the function) wraps first (innermost); `decorator_x` wraps second (outermost). Execution goes outside-in, then inside-out.
</details>

### Drill 12 — `functools.wraps`
Without `functools.wraps`, what would `task.__name__` show after being decorated by a decorator whose inner function is named `inner`?
<details><summary>Solution</summary>

`"inner"` — the decorated function's identity leaks to whatever the wrapper function was named, not the original function's real name (`"task"`).
</details>

### Drill 13 — `os.getenv` safety
What's the difference in behavior between `os.environ["API_KEY"]` and `os.getenv("API_KEY")` when `API_KEY` was never set?
<details><summary>Solution</summary>

`os.environ["API_KEY"]` raises `KeyError` immediately. `os.getenv("API_KEY")` returns `None` safely, no crash — same safety pattern as `dict.get()` vs direct `dict[key]` indexing.
</details>

### Drill 14 — discriminated unions
You have `Union[Cat, Dog] = Field(discriminator="pet_type")`, and you pass `{"pet_type": "bird", ...}`. Does the error message mention `Cat`, `Dog`, both, or neither?
<details><summary>Solution</summary>

Both — Pydantic reports the failure for EVERY candidate branch (`pet.cat.pet_type` and `pet.dog.pet_type`), since `"bird"` doesn't match either `Literal` value. This dual-branch reporting is the clear-error advantage of a discriminated union.
</details>

### Drill 15 — `TypeAdapter`
Without writing a `BaseModel` class, how would you validate that a value is a `list` of `str`, using something learned today?
<details><summary>Solution</summary>

```python
from pydantic import TypeAdapter
adapter = TypeAdapter(list[str])
adapter.validate_python(["a", "b", "c"])
```
</details>
