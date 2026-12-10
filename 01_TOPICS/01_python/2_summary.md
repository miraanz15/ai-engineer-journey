# Python for AI — Summary Sheet

> Quick-reference only. Full explanations with analogies and real output live in `1_theory.md` and `3_examples.md`. This page is for fast revision, not first-time learning.

---

## Core data types

| Type | Mutable? | Ordered? | Duplicates? | Key use |
|---|---|---|---|---|
| `list` | Yes | Yes | Yes | general-purpose sequence |
| `tuple` | No | Yes | Yes | fixed record, hashable (can be dict key/set element) |
| `dict` | Yes | Yes (insertion order) | Keys unique | label → value lookup, O(1) |
| `set` | Yes | No | No | uniqueness, O(1) membership, union/intersection/difference |

**`list` methods:** `append`, `insert`, `extend`, `remove`, `pop`, `clear`, `index`, `count`, `sort`, `reverse`, `copy` (shallow).
**`dict` methods:** `.get(k, default)` (safe), `.pop(k, default)`, `.update()`, `.setdefault()`, `.keys()/.values()/.items()`.
**`set` ops:** `|` union, `&` intersection, `-` difference, `.add`, `.remove` (raises), `.discard` (safe).
**Shallow vs deep copy:** shallow copies outer container only (nested mutables shared); `copy.deepcopy()` copies all the way down.

## `collections` module

- `Counter(iterable)` — counts elements; `.most_common(n)` → list of tuples; never `KeyError` on missing key (returns 0).
- `defaultdict(factory)` — auto-creates missing keys via factory (`list`, `int`, `set`); reading a missing key CREATES it.
- `deque` — O(1) append/pop at BOTH ends (`append`, `appendleft`, `pop`, `popleft`); used for BFS and sliding windows.

## Control flow & functions

- `if`/`elif`/`else` chain runs ONE branch only; separate `if`s each check independently.
- `continue` before a later `break` in the same iteration SKIPS the `break` check entirely for that round.
- `print()` ≠ `return` — printing inside a function never gives the caller a usable value; no `return` means the function returns `None`.
- **Mutable default argument trap:** `def f(x, items=[])` — the default list is created ONCE at definition time, shared across every call. Fix: `items=None`, then `if items is None: items = []` inside.
- `*args` collects extra positional args into a tuple; `**kwargs` collects extra keyword args into a dict.

## f-strings & comprehensions

- `f"{value:.2f}"` — 2 decimal places, standard rounding.
- List comprehension: `[expr for item in iterable if cond]` — condition checked BEFORE expression; `[[0]*n for _ in range(n)]` needed for independent rows (`[[0]*n]*n` shares one inner list).
- Dict comprehension: `{k_expr: v_expr for item in iterable}`.

## OOP

- `class` = blueprint, object/instance = one real thing made from it.
- `__init__(self, ...)` runs automatically on creation; `self` = "this exact instance."
- `__str__` controls what `print(obj)` shows; class attributes are SHARED across instances, instance attributes (`self.x = ...`) are separate per object.
- Inheritance: `class Child(Parent):`; `super().__init__(...)` calls the parent's version without duplicating its logic.

## Type hints

- `name: str`, `age: int` — documentation/tooling only, NOT enforced at runtime by plain Python.

## Pydantic v2 — the big one

| Feature | One-line meaning |
|---|---|
| `BaseModel` | base class that gives real runtime validation (unlike plain type hints) |
| Type coercion | lax mode converts compatible types (e.g. `"30"` → `30` for an `int` field) |
| Required vs Optional | no default = required; `Optional[X]` does NOT auto-default to `None` in v2 — still required unless `= None` given |
| `Field()` | `default`, `default_factory`, `gt/ge/lt/le`, `min_length/max_length`, `pattern`, `strict`, `alias`, `description`, `frozen`, `exclude`, `deprecated` |
| `EmailStr`/`AnyUrl`/`SecretStr` | validated email (needs `email-validator` pkg) / URL / masked string (`.get_secret_value()` to unmask) |
| `list[X]`/`Dict[K,V]` | same as plain Python generics, validated element-by-element |
| `Annotated[Type, Field(...)]` | attach constraints without reassigning the type itself |
| `@field_validator` | modes: `before`/`after`/`plain`/`wrap`; needs `cls` + `@classmethod` (no instance exists yet) |
| `@model_validator` | modes: `before`/`after`/`wrap`; `self` only in `mode="after"` (instance exists by then) |
| `@computed_field` | wraps `@property`; MUST have a return type (`-> str` or `return_type=`) |
| Nested models | errors use dot-path (`address.city`); nested model always prints `__repr__`-style even inside an outer `__str__` print |
| Serialization | `model_dump(exclude=, exclude_none=, by_alias=)`; construction needs the ALIAS name unless `populate_by_name=True` |
| `ConfigDict` | `extra`, `populate_by_name`, `str_strip_whitespace`, `frozen`, `strict`, `validate_assignment` |
| v1→v2 renames | `.dict()`→`.model_dump()`, `.json()`→`.model_dump_json()`, `@validator`→`@field_validator`, `@root_validator`→`@model_validator`, `class Config`→`model_config=ConfigDict()`, `.parse_obj()`→`.model_validate()`, `.copy()`→`.model_copy()`, `.schema()`→`.model_json_schema()` |
| Discriminated unions | `Union[A,B] = Field(discriminator="field")` — faster + clearer errors than a plain Union of models |
| `model_json_schema()` | classmethod, no instance needed — returns a `dict`; `json.dumps()` converts to real JSON text |
| `TypeAdapter` | validates a plain type (`list[int]`, etc.) with no `BaseModel` class needed — mirrors `model_validate`/`model_dump`/`json_schema` |

**Critical print-format fact:** `print(model)` uses `__str__` — space-separated, NO class name (`name='Amy' age=30`), NOT `User(name='Amy', age=30)` (that's `__repr__`, used by direct REPL display).

## `logging` module

- Levels (low→high): `DEBUG`(10) `INFO`(20) `WARNING`(30) `ERROR`(40) `CRITICAL`(50). Minimum level shows that level and everything above.
- `basicConfig()` configures the ROOT logger once only (later calls ignored unless `force=True`); `getLogger(__name__)` is the real production pattern — `__name__` is `"__main__"` if run directly, the dotted module path if imported.
- `getLogger()` / `getLogger("same name")` always returns the SAME cached object.
- TWO independent level checks: logger's own `.setLevel()`, then EACH handler's own `.setLevel()` — one handler rejecting a message has zero effect on another handler.
- `StreamHandler` (console) / `FileHandler(path)` (file, auto-creates, appends); `Formatter(fmt)` controls the exact text layout.
- `logger.exception(msg)` = `logger.error(msg, exc_info=True)` — only works inside an `except` block, captures the full traceback.
- Propagation (`.propagate`, default `True`): a named logger's message ALSO travels to root by default — causes DUPLICATE output if both have handlers; fix with `.propagate = False`.
- `RotatingFileHandler(path, maxBytes=, backupCount=)` — auto-rotates when file hits `maxBytes`; `.1` = newest backup, higher number = older; oldest deleted past `backupCount`.

## `argparse`

- Positional args (no `--`) = required, read by order. Optional args (`--flag`) can have `default=`, `required=True`, `choices=[...]`, `action="store_true"` (boolean flag), `nargs="+"` (collect multiple into a list).
- `argparse` auto-generates `--help`, auto-validates `choices`/`required`/`type`, with zero manual `if` checks.
- **Shell gotcha:** an unquoted `*` gets expanded by bash BEFORE Python ever runs — always quote special shell characters.

## Decorators

1. Functions are first-class objects — can be stored, passed, returned (no `()` = refer to it, not call it).
2. Closures — an inner function remembers an outer variable even after the outer function returns.
3. `@decorator` = `name = decorator(name)`, applied automatically.
4. `wrapper(*args, **kwargs)` + `func(*args, **kwargs)` lets one decorator work on ANY function signature.
5. `functools.wraps(func)` on `wrapper` fixes `__name__`/`__doc__` leaking as `wrapper`'s own instead of the original function's.
6. Decorator factory: `repeat(3)` → returns a real decorator → applied to the function — 3 nested layers, for a decorator that needs its OWN setting.
7. Stacking: `@a` above `@b` means `b` wraps FIRST (innermost); execution goes outside-in, then inside-out (`a`'s before → `b`'s before → real function → `b`'s after → `a`'s after).

## `os.getenv`

- `os.getenv(key, default=None)` — safe, never crashes. `os.environ[key]` (direct indexing) raises `KeyError` if missing.
- Real pattern: `os.getenv("LOG_LEVEL", "WARNING")` — same code, different behavior per environment, no code changes needed.
- Real secrets stay in a `.env` file (never committed), loaded via `python-dotenv`'s `load_dotenv()`.
