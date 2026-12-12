# Python for AI — Flashcards

> Short Q -> A for daily spaced-repetition revision. Cover the answer, say it out loud, then check. Score Easy/OK/Forgot (see `05_REVISION/flashcards_all.md` for the cumulative deck).

---

## Data types

**Q: Which of list/tuple/dict/set is immutable?**
A: `tuple`.

**Q: Why can a tuple be a dict key or set element, but a list can't?**
A: Tuples are immutable, so Python can trust their contents never change (hashable). Lists are mutable → `TypeError: unhashable type: 'list'`.

**Q: `append` vs `extend` on a list?**
A: `append` adds ONE item (even if it's a list, it nests). `extend` adds each element of the given iterable separately.

**Q: Shallow copy vs deep copy?**
A: Shallow copies the outer container only — nested mutables are SHARED. `copy.deepcopy()` copies all the way down, fully independent.

**Q: `d.get(k, default)` vs `d[k]`?**
A: `.get()` never crashes, returns the default if missing. `d[k]` raises `KeyError` if missing.

**Q: `remove` vs `discard` on a set?**
A: `remove` raises `KeyError` if missing. `discard` silently does nothing if missing.

## `collections`

**Q: Does `Counter` raise `KeyError` on a missing key?**
A: No — returns `0`.

**Q: What does `defaultdict(list)` do when you read a missing key?**
A: Auto-creates that key with an empty list — and the key now actually exists afterward, just from reading it.

**Q: Why is `deque` better than `list` for BFS?**
A: `deque.popleft()` is O(1); `list.pop(0)` is O(n) — shifts every other element.

## Control flow & functions

**Q: Does `print()` inside a function give the caller a usable value?**
A: No — only `return` does. No `return` means the function returns `None`.

**Q: What's wrong with `def f(x, items=[])`?**
A: The default list is created ONCE at definition time and SHARED across every call. Fix: `items=None`, then create a fresh list inside if `None`.

**Q: `*args` vs `**kwargs`?**
A: `*args` collects extra positional arguments into a tuple. `**kwargs` collects extra keyword arguments into a dict.

## OOP

**Q: What does `self` mean?**
A: "This exact instance" — automatically passed as the first argument to every instance method.

**Q: Class attribute vs instance attribute?**
A: Class attribute (defined in the class body) is SHARED by all instances. Instance attribute (`self.x = ...` in `__init__`) is separate per object.

**Q: What does `super().__init__(...)` do?**
A: Calls the parent class's `__init__`, so the child doesn't need to duplicate the parent's setup logic.

## Pydantic v2 — core

**Q: Does plain Python `name: str` enforce anything at runtime?**
A: No — just documentation/tooling. `BaseModel` is what actually validates at runtime.

**Q: Does `Optional[str]` auto-default to `None` in Pydantic v2?**
A: No — this changed from v1. A field is still required unless `= None` (or another default) is explicitly given.

**Q: What does `print(user)` actually show for a Pydantic model — `User(name='Amy', age=30)` or `name='Amy' age=30`?**
A: `name='Amy' age=30` — Pydantic's `__str__`, space-separated, no class name. The comma/class-name version is `__repr__`, used for direct REPL display, not `print()`.

**Q: Why does `@field_validator` use `cls`, but `@model_validator(mode="after")` uses `self`?**
A: `@field_validator` runs before an instance fully exists; `@model_validator(mode="after")` runs after, so an instance (`self`) is available.

**Q: Is a return type required on `@computed_field`?**
A: Yes — either `-> type` on the method or `return_type=` in the decorator; omitting it raises `PydanticUserError`.

**Q: `model_dump()` vs `model_dump_json()`?**
A: `model_dump()` returns a Python dict. `model_dump_json()` returns a JSON-formatted string, in one step.

**Q: By default, must a model be constructed using the alias or the real field name?**
A: The ALIAS, unless `populate_by_name=True` is set in `model_config`.

**Q: `User(**data)` vs `User.model_validate(data)` — what's the real difference?**
A: `**data` requires every key to be a valid Python identifier (plain `**` unpacking rule). `model_validate()` has no such restriction and can also accept non-dict objects via `from_attributes=True`.

**Q: Pydantic v1 → v2: `.dict()`, `@validator`, `class Config`?**
A: `.model_dump()`, `@field_validator` (+ `@classmethod`), `model_config = ConfigDict(...)`.

**Q: What's a discriminated union, and why use it over a plain Union of models?**
A: A Union of models with one shared `Literal` field (the discriminator) telling Pydantic exactly which shape to check — faster, and gives clearer dual-branch errors than guessing across a plain Union.

**Q: Does `model_json_schema()` need an instance?**
A: No — it's a classmethod; works identically called on the class or an instance, since the schema only needs field definitions, not real data.

**Q: What does `TypeAdapter` let you validate that `BaseModel` normally can't easily?**
A: A plain type with no class at all — e.g. `TypeAdapter(list[int])` — same validate/dump/schema powers, no model needed.

## `logging`

**Q: Why use `logging` instead of `print()` in production?**
A: `print()` only shows on screen right now with no persistence/levels/timestamps. `logging` can write to a file, filter by severity, and run unattended on a server.

**Q: Order of the 5 logging levels, low to high?**
A: `DEBUG` (10) < `INFO` (20) < `WARNING` (30) < `ERROR` (40) < `CRITICAL` (50).

**Q: `basicConfig()` vs `getLogger(__name__)`?**
A: `basicConfig()` configures the ROOT logger once, for small scripts. `getLogger(__name__)` is the real production pattern — one logger per file, named after the module.

**Q: What is `__name__` when a script is run directly vs imported?**
A: Run directly → `"__main__"`, always, regardless of filename. Imported → the real dotted module path.

**Q: If a message passes the logger's level check, does it automatically pass every attached handler's check too?**
A: No — each handler independently checks the SAME message against its OWN level; one handler rejecting it has zero effect on another handler.

**Q: `logger.exception("msg")` vs `logger.error("msg")`?**
A: `.exception()` = `.error(msg, exc_info=True)` — also attaches the full traceback; only works inside an `except` block.

**Q: What causes duplicate log output, and how do you fix it?**
A: A named logger has its OWN handler AND propagation (`.propagate`, default `True`) also sends it to root's handler. Fix: `logger.propagate = False`.

**Q: In `RotatingFileHandler`, which backup is newest — `.1` or `.2`?**
A: `.1` is the most recent backup; higher numbers are older; the no-suffix active file is newest of all.

## `argparse`

**Q: Positional vs optional arguments?**
A: Positional (no `--`) are required, read by position. Optional (`--flag`) can have a `default`, and need `required=True` to force them.

**Q: What does `action="store_true"` do?**
A: Makes the argument a boolean flag — its mere presence sets it `True`; absence leaves it `False`. No value typed after it.

**Q: Why did `python3 script.py 5 3 *` fail with a huge file list error?**
A: Bash expands an unquoted `*` into every filename in the directory BEFORE Python runs — shell globbing, not a Python bug. Fix: quote it (`"*"`).

## Decorators

**Q: What does "functions are first-class objects" mean?**
A: A function can be stored in a variable, passed as an argument, and returned from another function — just like any other value.

**Q: What is a closure?**
A: An inner function that remembers a variable from its enclosing (outer) function's scope, even after the outer function has finished running.

**Q: `@my_decorator` above a function is shorthand for what?**
A: `some_function = my_decorator(some_function)`.

**Q: Does `wrapper`'s name have to be `wrapper`?**
A: No — arbitrary identifier, any name works identically. It's just convention.

**Q: Why does a decorator's `wrapper` need `*args, **kwargs`?**
A: So the SAME decorator can work on any function, regardless of how many arguments it takes.

**Q: What problem does `functools.wraps(func)` fix?**
A: Without it, the decorated function's `__name__`/`__doc__` incorrectly show `wrapper`'s own metadata instead of the original function's.

**Q: What is a "decorator factory"?**
A: A function that takes the decorator's OWN setting (e.g. `repeat(3)`) and returns a properly configured real decorator — 3 nested layers instead of 2.

**Q: `@a` then `@b` stacked on one function — which wraps first?**
A: `b` (closest to the function) wraps first and becomes the INNERMOST layer; `a` wraps second, becoming the outermost. Execution: a-before → b-before → real function → b-after → a-after.

## `os.getenv`

**Q: `os.getenv(key, default)` vs `os.environ[key]`?**
A: `os.getenv` never crashes — returns `default` (or `None`) if missing. `os.environ[key]` raises `KeyError` if missing.

**Q: Why keep secrets in environment variables instead of hardcoding them in `.py` files?**
A: Hardcoded secrets end up in Git history, readable by anyone with repo access, forever. Environment variables (often loaded from a `.env` file excluded via `.gitignore`) keep secrets outside the codebase.

## Integration project — Data Cleaning Tool

**Q: Fail-open vs fail-closed, for handling invalid records?**
A: Fail-open = keep invalid records but flag them (don't lose data). Fail-closed = drop invalid records entirely (guarantee every output record is valid). A real tool often supports both, via a flag like `--strict`.

**Q: Why clean a record (strip whitespace, fix casing) BEFORE validating it, not after?**
A: Validation alone wouldn't catch cosmetic problems like extra whitespace — the record would still pass, but the SAVED output would stay messy. Clean-then-validate ensures the final data is both correctly formatted and correctly valid.

**Q: How do you detect exact duplicate dicts, given a plain dict can't go into a `set()`?**
A: Convert each whole record to a comparable string via `json.dumps(record, sort_keys=True)`, and track those strings in a `set()` instead of the dicts themselves. `sort_keys=True` ensures identical content always produces an identical string, regardless of original key order.

**Q: Why is matching duplicates on ONE field (like `record["age"] in seen_ages`) wrong?**
A: It wrongly flags two completely different records as duplicates if they merely share one coincidental field value. "Exact duplicate" means EVERY field matches simultaneously — comparing the whole record as one string achieves this; separate per-field checks do not.

A: Hardcoded secrets end up in Git history, readable by anyone with repo access, forever. Environment variables (often loaded from a `.env` file excluded via `.gitignore`) keep secrets outside the codebase.
