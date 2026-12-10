# Python for AI — Resources

> Official docs for THIS topic only. Every link below was fetched and verified live before being added here (2026-12-10).

---

## Pydantic v2

- [Pydantic v2 — Get Started](https://pydantic.dev/docs/validation/latest/get-started/) — official docs homepage (`docs.pydantic.dev/latest/` redirects here).
- [Pydantic — Validators](https://pydantic.dev/docs/validation/latest/concepts/validators/) — `@field_validator`, `@model_validator`, modes, `cls` vs `self`.
- [Pydantic — Unions](https://pydantic.dev/docs/validation/latest/concepts/unions/) — plain Unions and discriminated unions (the LLM tool-calling pattern).
- [Pydantic — JSON Schema](https://pydantic.dev/docs/validation/latest/concepts/json_schema/) — `model_json_schema()` in full detail.
- [Pydantic — TypeAdapter](https://pydantic.dev/docs/validation/latest/api/pydantic/type_adapter/) — validating plain types with no `BaseModel` class.

## `logging` module

- [Python — `logging` module reference](https://docs.python.org/3/library/logging.html) — full official reference: levels, `Logger`, `Handler`, `Formatter`.
- [Python — `logging.handlers`](https://docs.python.org/3/library/logging.handlers.html) — `RotatingFileHandler` and other handler types.
- [Python — Logging HOWTO](https://docs.python.org/3/howto/logging.html) — official beginner-to-intermediate tutorial, good second pass after the reference docs.

## `argparse`

- [Python — `argparse` module reference](https://docs.python.org/3/library/argparse.html) — `add_argument()`, `choices`, `required`, `action`, `nargs`, all covered here.

## Decorators

- [Python — Glossary: decorator](https://docs.python.org/3/glossary.html#term-decorator) — the official one-paragraph definition, useful for a precise interview-ready phrasing.
- [Python — `functools.wraps`](https://docs.python.org/3/library/functools.html#functools.wraps) — official reference for the identity-preserving fix.

*Note: a commonly recommended third-party decorators tutorial (realpython.com/primer-on-python-decorators) returned a 403 Forbidden when checked and could not be verified — left out rather than linking a dead/blocked page. The official glossary + `functools` docs above cover everything taught in this topic.*

## `os.getenv`

- [Python — `os.getenv`](https://docs.python.org/3/library/os.html#os.getenv) — official reference, including the relationship to `os.environ`.
