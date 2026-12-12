# Python for AI — Interview Questions & Answers

> Format per question: Simple answer (say this) → Deeper answer (if they push) → What they're really testing → Likely follow-up.

---

### Python fundamentals

**Q1. What's the difference between a list and a tuple, and why does it matter?**
Simple answer: a list can change after it's made, a tuple cannot.
Deeper answer: because a tuple is immutable, Python can trust its contents will never change — this is exactly why a tuple can be used as a dict key or set element, while a list cannot (`TypeError: unhashable type`).
What they're really testing: whether you know immutability has a real practical consequence, not just a definition.
Likely follow-up: "why can't a list be a dict key?" — because dict keys must be hashable, and hashability requires the object to never change after creation.

**Q2. What happens if you use a mutable default argument like `def f(x, items=[])`?**
Simple answer: the empty list is created only once, when the function is defined, and every call that doesn't pass its own list shares that SAME list.
Deeper answer: each call that relies on the default appends to the SAME object in memory — `collect(1)` then `collect(2)` both show `[1, 2]`, proven with `a is b` returning `True`. The fix is `items=None`, then create a fresh list inside the function body only if `items is None`.
What they're really testing: real hands-on Python experience — this is one of the most common "gotcha" interview questions, and most people have been burned by it once.
Likely follow-up: "why doesn't this happen with `items=0` as a default?" — because immutable defaults (numbers, strings, `None`) can't be mutated in place, so there's no shared-state bug possible.

**Q3. What's the difference between `.get()` and direct indexing (`d[k]`) on a dict?**
Simple answer: `.get()` never crashes on a missing key; direct indexing does.
Deeper answer: `d.get(k, default)` returns `default` (or `None`) if `k` isn't present. `d[k]` raises `KeyError` immediately if missing. `.get()` is the safe default choice whenever a key might not exist.
What they're really testing: defensive coding habits for real production code, where missing keys are common (API responses, user input).
Likely follow-up: "how would you count word frequency without `Counter`?" — `freq[word] = freq.get(word, 0) + 1`.

**Q4. Shallow copy vs deep copy — when does the difference actually matter?**
Simple answer: shallow copy only copies the outer container; nested objects (like a list inside a list) are shared between the original and the copy.
Deeper answer: `original.copy()`, `original[:]`, and `list(original)` are all shallow — any nested MUTABLE object is the SAME object in both. `copy.deepcopy()` recursively copies every nested level, giving full independence. It only matters when the container holds other mutable objects (lists of lists, lists of dicts) — a flat list of numbers has no difference at all.
What they're really testing: whether you understand Python's reference-vs-value semantics, not just memorized the two function names.
Likely follow-up: "is `[[0]*3]*3` safe for a 2D grid?" — no, it creates 3 references to the SAME inner list; use `[[0]*3 for _ in range(3)]` instead.

**Q5. What's a closure, and why does it matter for decorators?**
Simple answer: a closure is an inner function that remembers a variable from the outer function that created it, even after the outer function has finished running.
Deeper answer: when a nested function references a variable from its enclosing scope, Python keeps that variable ("free variable") alive specifically for the inner function, through normal reference counting — no special syntax needed. A decorator's `wrapper` is itself a closure that remembers the original function (`func`) it's wrapping.
What they're really testing: whether decorators are genuinely understood as a mechanism, not just memorized as "the `@` thing."
Likely follow-up: "does each call to the outer function create an independent closure?" — yes, e.g. `make_multiplier(3)` and `make_multiplier(5)` each produce their own closure with its own captured value.

### Pydantic v2

**Q6. Why use Pydantic instead of plain Python type hints?**
Simple answer: plain type hints (`name: str`) are just documentation — Python never checks them at runtime. Pydantic actually validates data and raises a clear error if it's wrong.
Deeper answer: `BaseModel` performs real runtime validation and type coercion (e.g. `"30"` → `30` for an `int` field in lax mode), raises a structured `ValidationError` listing every failing field, and gives serialization (`model_dump()`) and JSON Schema generation for free — none of which plain type hints provide.
What they're really testing: real production API/data-validation experience — this is the standard library behind FastAPI request/response models.
Likely follow-up: "what's the difference between Pydantic v1 and v2?" — v2 renamed most methods (`.dict()`→`.model_dump()`, `@validator`→`@field_validator`, etc.) and is built on a faster Rust core (`pydantic-core`).

**Q7. Does `Optional[str]` automatically make a field default to `None` in Pydantic v2?**
Simple answer: no — this is a common misconception. The field is still required unless an explicit default (like `= None`) is given.
Deeper answer: this changed between Pydantic v1 and v2 — v1 auto-defaulted `Optional` fields to `None`; v2 removed that behavior for stricter correctness. `Optional[str]` only means "this field's TYPE can be `str` or `None`" — it says nothing about whether a value must be supplied.
What they're really testing: attention to a real, specific version-behavior change, not surface-level familiarity.
Likely follow-up: "how do you make a truly optional field with a `None` default?" — `nickname: Optional[str] = None`.

**Q8. What's the actual difference between `@field_validator` and `@model_validator`?**
Simple answer: `@field_validator` checks ONE field by itself. `@model_validator` checks the WHOLE model, so it can compare multiple fields against each other.
Deeper answer: `@field_validator` needs `cls` and `@classmethod` because it runs before a full instance exists; it supports modes `before`/`after`/`plain`/`wrap`. `@model_validator(mode="after")` uses `self` because an instance already exists by then; it supports `before`/`after`/`wrap`. A validator raising `ValueError` has it wrapped by Pydantic into a structured `ValidationError`.
What they're really testing: whether multi-field validation logic (e.g. "end date must be after start date") is understood, not just single-field checks.
Likely follow-up: "why would you ever need `mode='before'` on a model validator?" — to transform/normalize raw input data before Pydantic's own field-level validation runs on it.

**Q9. How would you validate an LLM tool-call response that could be one of several different shapes?**
Simple answer: use a discriminated union — a Union of models sharing one field (like `"type"`) that tells Pydantic exactly which shape to check.
Deeper answer: `Union[ToolA, ToolB] = Field(discriminator="type")`, where each model has a `Literal["a"]`/`Literal["b"]` field. This is faster than a plain Union (no guessing across types) and gives clearer errors — a mismatched discriminator value shows the failure for every branch, not one ambiguous message.
What they're really testing: direct, real AI-engineering relevance — this is exactly how LLM tool-calling/structured-output validation is done in practice.
Likely follow-up: "how do you generate the JSON Schema an LLM API needs for a tool?" — `SomeModel.model_json_schema()`, then `json.dumps()` if it needs to leave the Python process as text.

**Q10. `model_validate(data)` vs `SomeModel(**data)` — is there a real difference?**
Simple answer: for a normal dict with simple key names, they behave the same. The real difference shows up with unusual keys or non-dict data.
Deeper answer: `**data` relies on Python's own keyword-unpacking, which requires every key to be a valid Python identifier — a key like `"first-name"` (with a hyphen) would raise a `TypeError` before Pydantic even runs. `model_validate(data)` has no such restriction, and can additionally accept non-dict objects (e.g. ORM rows) via `from_attributes=True`.
What they're really testing: depth beyond the common/easy case — most people only know the happy path.
Likely follow-up: "what does `model_validate_json()` add over `model_validate()`?" — it parses JSON text and validates in one step, rather than requiring a separate `json.loads()` first.

### `logging`

**Q11. Why does production code use `logging` instead of `print()` statements?**
Simple answer: `print()` only shows on screen right now — nothing is saved. `logging` can save to a file, filter by importance, and work on a server nobody is watching live.
Deeper answer: `logging` provides severity levels (filter noise in production but see everything in development), automatic timestamps, and the ability to send the same message to multiple destinations (console + file) via different handlers — all without touching the application's own logic.
What they're really testing: real production/deployment experience, not just scripting.
Likely follow-up: "how would you make log verbosity configurable between dev and prod without code changes?" — `os.getenv("LOG_LEVEL", "WARNING")`, read once at startup.

**Q12. Two loggers both print the same message twice — what's happening, and how do you fix it?**
Simple answer: the named logger has its own handler, and by default it ALSO forwards ("propagates") its messages up to the root logger, which has a separate handler — so both handlers print it.
Deeper answer: every logger's `.propagate` attribute defaults to `True`. If `basicConfig()` was called (attaching a handler to root) AND a named logger has its own handler too, every message gets processed by both. Fix: `logger.propagate = False` on the named logger, so its messages stay local.
What they're really testing: a real, commonly-hit production bug — this question filters for hands-on debugging experience with the logging module specifically.
Likely follow-up: "does a logger with NO handler of its own lose messages?" — no, it still relies on propagation to reach an ancestor's handler (or Python's built-in "handler of last resort" if nothing anywhere has a handler).

**Q13. How do you prevent a log file from growing forever on a long-running server?**
Simple answer: use `RotatingFileHandler` instead of a plain `FileHandler` — it automatically rotates the file once it hits a size limit, and deletes the oldest backups past a set count.
Deeper answer: `RotatingFileHandler(path, maxBytes=, backupCount=)` renames the active file to `.1` (pushing any existing `.1` to `.2`, etc.) once it reaches `maxBytes`, starts a fresh active file, and deletes backups beyond `backupCount`.
What they're really testing: awareness of real operational concerns beyond "just write some logs" — disk space and log searchability at scale.
Likely follow-up: "is there an OS-level alternative?" — yes, `logrotate` on Linux, often used instead of or alongside Python-level rotation.

### Decorators

**Q14. What is a decorator, in your own words?**
Simple answer: a function that takes another function, and gives back a new function that adds extra behavior around it, without changing the original function's own code.
Deeper answer: `@my_decorator` above a function is shorthand for `func = my_decorator(func)`. The decorator typically returns a closure (`wrapper`) that calls the original function from inside, plus whatever extra logic runs before/after. This relies on functions being first-class objects and on closures to keep the original function reachable.
What they're really testing: whether decorators are understood mechanically, not just as "that `@` syntax I copy from tutorials."
Likely follow-up: "why does `wrapper` usually take `*args, **kwargs`?" — so the same decorator works on any function, regardless of its specific argument signature.

**Q15. What problem does `functools.wraps` solve?**
Simple answer: without it, a decorated function's name and docstring incorrectly show the wrapper's own name/docstring, not the real function's.
Deeper answer: after decoration, the function name actually refers to `wrapper`, so `func.__name__` and `func.__doc__` report `wrapper`'s own metadata. `functools.wraps(func)`, applied to `wrapper`, copies the original function's `__name__`/`__doc__` (and a few other attributes) onto `wrapper`, fixing identity/debugging/documentation tooling that relies on those attributes.
What they're really testing: attention to real side effects of decorators, not just the happy-path behavior.
Likely follow-up: "does this affect how the function actually runs?" — no, it's purely about metadata/identity, not behavior.

**Q16. If two decorators are stacked on one function, what order do they actually run in?**
Simple answer: the one closest to the function (the bottom one) wraps first and ends up as the innermost layer.
Deeper answer: `@a` then `@b` stacked is `func = a(b(func))` — `b` wraps the real function first; `a` wraps the already-wrapped result second. Execution order when called: `a`'s "before" code, then `b`'s "before" code, then the real function, then `b`'s "after" code, then `a`'s "after" code — outside-in on the way in, inside-out on the way back.
What they're really testing: whether the mental model goes beyond "decorators exist" into genuinely understanding execution order, which real frameworks (Flask route stacks, etc.) depend on.
Likely follow-up: "can a decorator take its own argument, like `@repeat(3)`?" — yes, a decorator factory: a function taking the setting, returning a real decorator, which itself returns `wrapper` — three nested layers instead of two.

### `argparse` & `os.getenv`

**Q17. Why would you use `argparse` instead of reading `sys.argv` directly?**
Simple answer: `sys.argv` just gives raw, unparsed text with no validation. `argparse` converts, validates, and auto-generates help text.
Deeper answer: `argparse` handles type conversion (`type=int`), restricts allowed values (`choices=`), enforces required arguments, supports boolean flags (`action="store_true"`) and multi-value arguments (`nargs=`), and produces clear, consistent error messages — all without manual `if` checks.
What they're really testing: whether real CLI-tool-building experience exists, beyond toy scripts.
Likely follow-up: "what happens if you pass an unquoted `*` as an argument in bash?" — bash expands it into every filename in the current directory before Python even runs (shell globbing) — a real gotcha, not a Python bug.

**Q18. Why read configuration/secrets from environment variables instead of hardcoding them?**
Simple answer: a hardcoded secret in a `.py` file ends up in Git history, visible to anyone with repo access, forever.
Deeper answer: `os.getenv(key, default)` reads from the OS environment safely (never crashes, unlike `os.environ[key]`), letting the exact same code behave differently per environment (dev vs prod) without any code change. Real secrets typically live in a `.env` file excluded via `.gitignore`, loaded at startup with `python-dotenv`'s `load_dotenv()`.
What they're really testing: security hygiene habits — a direct, practical concern for any real deployed project (like ScreenerAI).
Likely follow-up: "how would you make the logging level configurable per environment?" — `os.getenv("LOG_LEVEL", "WARNING")`, feeding directly into `logger.setLevel(...)`.

### Integration project — Data Cleaning Tool

**Q19. How would you handle invalid records when cleaning a dataset — drop them, or keep them?**
Simple answer: it depends on what the data is used for afterward, so a real tool often supports BOTH, with a flag to choose.
Deeper answer: this is the "fail-open vs fail-closed" pattern. Fail-open (keep invalid records, but flag them, e.g. `record["_invalid"] = True`) preserves every record for later manual review — good when losing data entirely is worse than keeping a flagged bad record. Fail-closed (drop invalid records entirely, e.g. behind a `--strict` CLI flag) guarantees every record in the output is 100% valid — good when downstream code genuinely cannot handle any invalid record at all.
What they're really testing: whether you think about data pipelines as having real consequences downstream, not just "does the code run without crashing."
Likely follow-up: "how would you let the caller choose between the two?" — an `argparse` boolean flag (`action="store_true"`), checked inside the same `except ValidationError:` block that already catches the failure.

**Q20. Why clean a record (strip whitespace, fix casing) BEFORE validating it, not after?**
Simple answer: fixing small, obviously-correctable problems first means the validation check only has to catch REAL problems, not cosmetic ones.
Deeper answer: if validation ran first on raw, uncleaned data, a field like `"  Amy Smith  "` would likely still PASS validation (extra whitespace doesn't make a string invalid), but the final SAVED output would still contain the ugly uncleaned data — defeating the purpose of a cleaning tool. Clean-then-validate ensures the saved result is both correctly FORMATTED and correctly VALID, in that order.
What they're really testing: whether you think about the actual end state of the data, not just whether each individual check "passes."
Likely follow-up: "how do you detect exact duplicate records fairly, without a plain Python dict (which isn't hashable) going into a set?" — convert each whole record into a comparable string via `json.dumps(record, sort_keys=True)`, and track those strings in a `set()` instead of the dicts themselves; `sort_keys=True` ensures two logically-identical records always produce the identical string regardless of original key order.
