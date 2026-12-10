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
