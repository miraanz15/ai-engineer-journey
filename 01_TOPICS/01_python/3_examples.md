# Python for AI — Worked Examples

> Real input/output from live predict-then-verify testing, plus "the wrong way" and why it breaks.

---

## 1. Mutability: list vs tuple

**Code run:**
```python
my_list = ["red", "green", "blue"]
my_list[0] = "yellow"
print(my_list)

my_tuple = ("red", "green", "blue")
my_tuple[0] = "yellow"
print(my_tuple)
```

**Real output (run live):**
```
>>> my_list = ["red", "green", "blue"]
>>> my_list[0] = "yellow"
>>> print(my_list)
['yellow', 'green', 'blue']
>>> my_tuple = ("red", "green", "blue")
>>> my_tuple[0] = "yellow"
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'tuple' object does not support item assignment
```

**Why:** `list` is mutable, so item assignment (`my_list[0] = ...`) is allowed and silently succeeds. `tuple` is immutable — there is no item-assignment operation defined on it, so Python raises `TypeError` immediately, before anything changes.

---

## 2. `append` vs `extend`

**Code:**
```python
a = [1, 2]
a.append([3, 4])
print(a)

b = [1, 2]
b.extend([3, 4])
print(b)
```

**Output:**
```
a = [1, 2, [3, 4]]
b = [1, 2, 3, 4]
```

**Why:** `append` adds the whole given object as ONE new item — here that object is a list, so it gets nested in as element index 2. `extend` unpacks the given iterable and adds each element separately. If you ever see an unexpectedly nested list where you expected flat numbers, `append` instead of `extend` is almost always the cause.

---

## 3. Single-item tuple gotcha

**Code:**
```python
print(type((1, 2)))
print(type(()))
```

**Predicted:** `tuple`, `tuple`
**Actual:** `<class 'tuple'>`, `<class 'tuple'>` — prediction was correct.

**Why:** `(1, 2)` has a comma between two values, which makes it a tuple regardless of parentheses. `()` with absolutely nothing inside is the one special case that is always an empty tuple without needing any comma — there's no ambiguity since there's no single value that the parentheses could otherwise be grouping.

Compare to the trap case (not run live, but critical to know):
```python
not_a_tuple = (5)      # just the integer 5 — parentheses here do nothing
is_a_tuple  = (5,)     # the trailing comma is what makes this a tuple
print(type(not_a_tuple))   # <class 'int'>
print(type(is_a_tuple))    # <class 'tuple'>
```

---

## 4. Shallow copy vs deep copy — pending live run

**Code to run:**
```python
import copy
original = [1, 2, [3, 4]]
shallow = original.copy()
deep     = copy.deepcopy(original)

shallow[2][0] = 99
print(original)
print(shallow)
print(deep)
```

**Expected output:**
```
original = [1, 2, [99, 4]]   # changed! nested list was SHARED with shallow
shallow  = [1, 2, [99, 4]]
deep      = [1, 2, [3, 4]]    # untouched — deepcopy made its own independent nested list
```

**Verified real output (confirmed 2026-12-10):** `[1, 2, [99, 4]]`, `[1, 2, [99, 4]]`, `[1, 2, [3, 4]]` — matches exactly.

---

## 5. `dict.get()` vs direct indexing

**Code:**
```python
d = {"a": 1, "b": 2}
print(d.get("c", 0))
print(d["c"])
```

**Predicted:** `0`, `KeyError`
**Real output (run live, after fixing two real syntax errors — see `4_drills.md` Live Practice Log):**
```
0
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'c'
```
Prediction confirmed correct.

---

## 6. Set operations: union, intersection, difference

**Code:**
```python
s1 = {1, 2, 3}
s2 = {2, 3, 4}
print(s1 | s2)
print(s1 & s2)
print(s1 - s2)
```

**First prediction (incorrect):** `{1, 2, 3}`, `{2, 3}`, `{1}` — union was wrong, forgot that `4` (only in `s2`) must be included.
**Corrected prediction:** `{1, 2, 3, 4}`, `{2, 3}`, `{1}`

**Real output (run live):**
```
{1, 2, 3, 4}
{2, 3}
{1}
```
Confirms: union (`|`) includes every element from EITHER set, intersection (`&`) keeps only elements in BOTH, difference (`-`) keeps only elements in the first set that are NOT in the second.

---

## 7. `print(..., end=" ")` in a loop

**Code:**
```python
for i in range(5):
    print(i, end=" ")
print("done")
```
**Predicted:** `0 1 2 3 4 done`
**Actual:** correct — `end=" "` replaces the default newline with a space, so all five numbers land on one line, and the final `print("done")` continues right after on that same line.

---

## 8. `chr(ord(c) + 1)` letter shift

**Code:**
```python
letter = 'a'
shifted = chr(ord(letter) + 1)
print(shifted)
```
**Predicted:** `b`
**Actual:** correct — `ord('a')` is `97`, `97 + 1 = 98`, `chr(98)` is `'b'`.

---

## 9. `split()` / `join()` — and a print-target mistake

**Code:**
```python
s = "hello world python"
words = s.split()
rejoined = "_".join(words)
print(rejoined)
```
**First prediction:** gave BOTH `words` (`['hello', 'world', 'python']`) and `rejoined` (`'hello_world_python'`) — both values were correct, but the code only has ONE `print()`, on `rejoined`.
**Actual terminal output:**
```
hello_world_python
```
**Lesson:** always check exactly which variable sits inside `print()` before predicting output — a correct intermediate value that's never printed doesn't appear in the output.

---

## 10. Slicing vs single indexing

**Code:**
```python
nums = [10, 20, 30, 40, 50]
print(nums[1:4])
print(nums[-1])
print(nums[::-1])
```
**First prediction (incorrect):** `[10, 20, 30, 40]`, `[10, 20, 30, 40, 50]`, `[50, 40, 30, 20, 10]`
**Corrected prediction:** `[20, 30, 40]`, `50`, `[50, 40, 30, 20, 10]`
**Real output (run live):**
```
[20, 30, 40]
50
[50, 40, 30, 20, 10]
```
**Why the first prediction was wrong:** for `nums[1:4]`, index 0 (`10`) was mistakenly included even though the slice starts at index 1. For `nums[-1]`, a single index (no colon) was mistaken for a slice — a single index always returns ONE plain value, never a whole list.

---

## 11. String query methods: `.startswith()` / `.endswith()` / `.find()`

**Code:**
```python
text = "  Interview Prep  "
cleaned = text.strip()
print(cleaned.startswith("Int"))
print(cleaned.endswith("Prep"))
print(cleaned.find("view"))
```
**Predicted:** `True`, `True`, `5`
**Actual:** correct — after `.strip()`, `cleaned` is `"Interview Prep"`. It starts with `"Int"`, ends with `"Prep"`, and `"view"` begins at index 5 (`I`=0, `n`=1, `t`=2, `e`=3, `r`=4, `v`=5).

---

## 12. `map()` with `len`

**Code:**
```python
words = ["cat", "dog", "bird"]
lengths = list(map(len, words))
print(lengths)
```
**Predicted:** `[3, 3, 4]`
**Actual:** correct.

---

## 13. `map()` + `input()` for reading numbers

**Code:**
```python
nums = list(map(int, input().split()))
print(nums)
print(sum(nums))
```
**Input typed:** `5 10 15`
**Predicted:** `[5, 10, 15]`, `30`
**Actual:** correct.

**Follow-up — what happens without `list()`:**
```python
nums = map(int, "5 10 15".split())
print(nums)          # <map object at 0x...>  <- NOT the values, just the object's memory address
print(list(nums))    # [5, 10, 15]             <- forces computation into a real list
```

---

## 14. `sorted()` with `key=lambda`

**Code:**
```python
people = [("Amy", 25), ("Bob", 19), ("Cara", 31)]
by_age = sorted(people, key=lambda p: p[1])
print(by_age)
```
**Predicted:** `[('Bob', 19), ('Amy', 25), ('Cara', 31)]`
**Actual:** correct — `key=lambda p: p[1]` extracts the age (index 1) from each tuple, so sorting is based on age ascending.

---

## 15. `lambda` basics

**Code:**
```python
square = lambda x: x * x
print(square(5))
```
**Predicted:** `25`
**Actual:** correct — `lambda x: x * x` makes an anonymous function that returns `x * x`; calling it with `5` gives `25`.

---

## 16. `max()` with `key=lambda`

**Code:**
```python
people = [("Amy", 25), ("Bob", 19), ("Cara", 31)]
oldest = max(people, key=lambda p: p[1])
print(oldest)
```
**Predicted:** `('Cara', 31)`
**Actual:** correct — `key=lambda p: p[1]` compares tuples by age; `max()` returns the full original tuple with the highest age.

---

## 17. `any()` / `all()` with a generator expression

**Code:**
```python
nums = [3, 7, 11, 15]
print(all(n % 2 == 1 for n in nums))
print(any(n % 2 == 0 for n in nums))
```
**First prediction (incorrect):** `True`, `True`
**Corrected prediction:** `True`, `False`
**Real output (run live):**
```
True
False
```
**Why the first prediction was wrong:** `nums` contains only odd numbers (`3, 7, 11, 15`), so no element satisfies `n % 2 == 0`. `any()` needs at least one `True` to return `True`; since every check is `False`, `any()` correctly returns `False`.

---

## 18. `sum()` and a counting one-liner

**Code:**
```python
nums = [10, 15, 20, 25, 30]
total = sum(nums)
count_even = sum(1 for n in nums if n % 2 == 0)
print(total)
print(count_even)
```
**Predicted:** `100`, `3`
**Actual:** correct — `10+15+20+25+30 = 100`; the even numbers are `10`, `20`, `30` (three of them), so the counting one-liner adds `1` three times.

---

## 19. Star unpacking

**Code:**
```python
data = [1, 2, 3, 4, 5, 6]
first, second, *middle, last = data
print(first, second, middle, last)
```
**Predicted:** `1, 2, [3, 4, 5], 6`
**Actual:** correct — two fixed names at the start (`first`, `second`) and one fixed name at the end (`last`) leave `*middle` to absorb everything in between.

---

## 20. `Counter` — missing key and `.most_common()`

**Code:**
```python
from collections import Counter
nums = [1, 2, 2, 3, 3, 3, 4]
counts = Counter(nums)
print(counts[5])
print(counts.most_common(1))
```
**First prediction (partially incorrect):** `0`, `(3, 3)` — missing-key answer correct, but `.most_common()` result was missing its wrapping list.
**Corrected prediction:** `0`, `[(3, 3)]`
**Real output (run live):**
```
0
[(3, 3)]
```
**Why the first prediction was wrong:** `.most_common(n)` ALWAYS returns a list of tuples, even when `n=1` — the bare tuple `(3, 3)` without the surrounding `[...]` is not what Python actually returns.

---

## 21. `defaultdict` — auto-creation on missing key access

**Code:**
```python
from collections import defaultdict
graph = defaultdict(list)
graph["A"].append("B")
graph["A"].append("C")
graph["B"].append("D")
print(graph["A"])
print(graph["Z"])
```
**Predicted:** `['B', 'C']`, `[]`
**Actual:** correct — `"A"` has `['B', 'C']` appended to it. `"Z"` was never explicitly added, but simply reading `graph["Z"]` triggers the `list` factory function, creating an empty list under `"Z"` automatically and returning it.

---

## 22. `deque` — append/appendleft/popleft

**Code:**
```python
from collections import deque
q = deque([10, 20, 30])
q.append(40)
q.appendleft(5)
first_out = q.popleft()
print(q)
print(first_out)
```
**Predicted:** `deque([10, 20, 30, 40])`, `5`
**Actual:** correct — `append(40)` adds to the right, `appendleft(5)` adds to the left, `popleft()` removes and returns the leftmost item (`5`), leaving `[10, 20, 30, 40]`.

---

## 23. List multiplication and the nested-list reference gotcha

**Code:**
```python
row = [0] * 4
print(row)
grid_wrong = [[0] * 2] * 2
grid_wrong[0][0] = 5
print(grid_wrong)
```
**First prediction (right values, wrong formatting):** `[0,0,0,0]`, then `[5,0],[5,0]` instead of the properly nested `[[5, 0], [5, 0]]`.
**Corrected/real output:**
```
[0, 0, 0, 0]
[[5, 0], [5, 0]]
```
**Why:** `[[0] * 2] * 2` repeats a REFERENCE to the same inner list twice, not two independent lists — setting `grid_wrong[0][0] = 5` changes BOTH rows, since they're the same underlying list object in memory.

---

## 24. `del` on dict vs list

**Code:**
```python
scores = {"Amy": 90, "Bob": 75, "Cara": 60}
del scores["Bob"]
print(scores)

nums = [1, 2, 3, 4, 5]
del nums[2]
print(nums)
```
**Predicted:** `{'Amy': 90, 'Cara': 60}`, `[1, 2, 4, 5]`
**Actual:** correct — `del scores["Bob"]` removes that key entirely; `del nums[2]` removes the value `3` at index 2, shifting `4` and `5` left by one position.

---

## 25. `sorted(dict)` keys-only vs sorting by value via `.items()`

**Code:**
```python
prices = {"apple": 3, "banana": 1, "cherry": 5}
print(sorted(prices))
print(sorted(prices.items(), key=lambda pair: pair[1]))
```
**First prediction (incorrect order on line 2):** `['apple', 'banana', 'cherry']`, `[('cherry', 5), ('apple', 3), ('banana', 1)]` — had the right pairs but in descending order, plus a tuple-syntax slip (colon instead of comma).
**Corrected prediction:** `['apple', 'banana', 'cherry']`, `[('banana', 1), ('apple', 3), ('cherry', 5)]`
**Expected real output:**
```
['apple', 'banana', 'cherry']
[('banana', 1), ('apple', 3), ('cherry', 5)]
```
**Why the first prediction was wrong:** `sorted()` defaults to ASCENDING order (no `reverse=True` was passed), so the smallest value (`banana`=1) comes first, not the largest. Also: tuples use commas between elements, never colons — `("apple": 3)` is a `SyntaxError`; the correct tuple syntax is `("apple", 3)`.

---

## 26. `if`/`elif`/`else` chain

**Code:**
```python
score = 72
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(grade)
```
**Predicted:** `C`
**Actual:** correct — `72 >= 70` is the first `True` condition reached (after `>=90` and `>=80` both fail), so the chain stops there with `grade = "C"`.

---

## 27. `continue` fires before `break` can be checked — the n=9 trap

**Code:**
```python
total = 0
for n in range(1, 11):
    if n % 3 == 0:
        continue
    if n > 8:
        break
    total += n
print(total)
```
**First prediction:** `7`
**Second prediction:** `30`
**Verified via direct execution (python3):** `27`
**Why both wrong predictions happened:** at `n=9`, `9 % 3 == 0` is `True`, so `continue` fires immediately and skips the rest of that iteration — the `n > 8` / `break` check is NEVER reached for `n=9`, even though `9 > 8` is also true. The loop only actually stops at `n=10`. Full trace: `n=1,2` → total=3; `n=3` skip; `n=4,5` → total=12; `n=6` skip; `n=7,8` → total=27; `n=9` skip (continue beats break); `n=10` → `break` fires, loop ends. Final `total=27`.

---

## 28. `print` vs `return` inside a function

**Code:**
```python
def square(n):
    print(n * n)

def cube(n):
    return n * n * n

x = square(4)
y = cube(4)
print(x)
print(y)
```
**Predicted (in order):** `16`, `None`, `64`
**Actual:** correct — `square(4)` prints `16` as a side effect of being called but returns nothing (`None`), so `print(x)` shows `None`. `cube(4)` returns `64` without printing anything itself, so `print(y)` shows `64`.

---

## 29. Mutable default argument trap

**Code:**
```python
def collect(x, items=[]):
    items.append(x)
    return items

a = collect(1)
b = collect(2)
print(a)
print(b)
print(a is b)
```
**First prediction (incomplete):** `a` = `[1]`, `b` = `[1, 2]` — got `b` right but assumed `a` stayed independent.
**Corrected prediction:** `a` = `[1, 2]`, `b` = `[1, 2]`, `a is b` = `True`
**Real output (run live):**
```
[1, 2]
[1, 2]
True
```
**Why the first prediction was wrong:** `items=[]` as a default is created ONCE, when the function is defined — not fresh on every call. Both `collect(1)` and `collect(2)` mutate that SAME shared list via `.append()`. Since `a` and `b` are just two names pointing to that one shared object, appending `2` through `b`'s call also changes what `a` sees, because they're literally the same list in memory (`a is b` proves it).

---

## 30. `*args` and `**kwargs` together

**Code:**
```python
def summarize(title, *values, **extra_info):
    print(title)
    print(values)
    print(extra_info)

summarize("Report", 10, 20, 30, author="Miraan", year=2026)
```
**Predicted:** `Report`, `(10, 20, 30)`, `{'author': 'Miraan', 'year': 2026}`
**Actual:** correct — `title` captures the first positional arg, `*values` collects the remaining positional args `10, 20, 30` into a tuple, `**extra_info` collects the keyword args `author=` and `year=` into a dict.

---

## 31. f-string rounding

**Code:**
```python
score = 87.456
name = "amy"
print(f"{name.capitalize()} scored {score:.1f}%")
```
**Predicted:** `Amy scored 87.4%`
**Verified via direct execution (python3):** `Amy scored 87.5%`
**Why the prediction was wrong:** `.capitalize()` part was right. The rounding was wrong — `87.456` rounded to 1 decimal place rounds UP to `87.5` (not down to `87.4`), since `87.456` is closer to `87.5` (distance `0.044`) than to `87.4` (distance `0.056`).

---

## 32. List comprehension with a filter condition

**Code:**
```python
words = ["apple", "fig", "banana", "kiwi"]
long_words_upper = [w.upper() for w in words if len(w) > 3]
print(long_words_upper)
```
**Predicted:** `['APPLE', 'BANANA', 'KIWI']`
**Actual:** correct — `"fig"` has length 3, which fails `len(w) > 3`, so it's dropped before `.upper()` is ever evaluated on it. The other three words pass the length check and get uppercased.

---

## 33. Dict comprehension with a filter condition

**Code:**
```python
nums = [1, 2, 3, 4, 5]
squares_dict = {n: n ** 2 for n in nums if n % 2 != 0}
print(squares_dict)
```
**Predicted:** `{1: 1, 3: 9, 5: 25}`
**Actual:** correct — only odd numbers (`1, 3, 5`) pass `n % 2 != 0`; each becomes a key mapped to its own square.

---

## 34. `__init__`, `self`, and independent instance attributes

**Code:**
```python
class Counter:
    def __init__(self, start=0):
        self.count = start

    def increment(self):
        self.count += 1

c1 = Counter()
c2 = Counter(10)
c1.increment()
c1.increment()
c2.increment()
print(c1.count)
print(c2.count)
```
**Predicted:** `2`, `11`
**Actual:** correct — `c1` starts at the default `0`, incremented twice → `2`. `c2` starts at `10` (explicitly passed), incremented once → `11`. Each instance keeps its own separate `count` attribute, even though both share the same `increment` method.

---

## 35. `__str__` dunder method with a mutating method

**Code:**
```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def __str__(self):
        return f"{self.owner}'s balance: {self.balance}"

a1 = Account("Miraan", 100)
a1.deposit(50)
print(a1)
```
**Predicted:** `Miraan's balance: 150`
**Actual:** correct — `deposit(50)` updates `self.balance` from `100` to `150`; `print(a1)` automatically calls `__str__()`, which returns the formatted string using the updated balance.

---

## 36. Inheritance with `super()` in both `__init__` and an overridden method

**Code:**
```python
class Shape:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"This is a {self.name}"

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("circle")
        self.radius = radius

    def describe(self):
        base = super().describe()
        return f"{base} with radius {self.radius}"

c = Circle(5)
print(c.describe())
```
**Predicted:** `This is a circle with radius 5`
**Actual:** correct — `super().__init__("circle")` sets `self.name = "circle"` via `Shape`'s constructor. `super().describe()` inside `Circle`'s overridden `describe()` calls `Shape`'s original version to get `"This is a circle"`, which is then extended with the radius.

---

## 37. Importing one function still runs the whole module (two-file trace)

**`utils.py`:**
```python
def add(a, b):
    return a + b

print("utils.py was loaded")

if __name__ == "__main__":
    print("running directly")
```
**`main.py`:**
```python
from utils import add
print(add(2, 3))
```
**Running `python main.py`:**
**First prediction (incomplete):** `5` — missed that importing triggers the whole module to run.
**Corrected prediction:**
```
utils.py was loaded
5
```
**Why:** `from utils import add` forces Python to run ALL of `utils.py`'s top-level code once, including `print("utils.py was loaded")`, which sits OUTSIDE the `if __name__` block. The `if __name__` block itself is skipped during import, since `__name__` is `"utils"` there, not `"__main__"`. Back in `main.py`, `add(2, 3)` then returns `5`, which gets printed.

---

## 38. `def` placed inside `if __name__` — breaks importability

**Code (`utils.py`):**
```python
if __name__ == "__main__":
    def add(a, b):
        return a + b
    print(add(2, 3))
```
**If another file does `from utils import add`:** raises `ImportError: cannot import name 'add' from 'utils'` — because during import, `__name__ == "__main__"` is `False`, so the entire block (including the `def`) never runs, meaning `add` was never actually created in `utils`'s namespace at all. This is why real code always defines functions/classes OUTSIDE the `if __name__` block.

---

## 39. `"w"` vs `"a"` file modes

**Code:**
```python
with open("log.txt", "w") as f:
    f.write("first entry\n")

with open("log.txt", "a") as f:
    f.write("second entry\n")

with open("log.txt", "r") as f:
    print(f.read())
```
**Predicted:**
```
first entry
second entry
```
**Actual:** correct — `"w"` creates `log.txt` fresh with `"first entry\n"`. `"a"` appends `"second entry\n"` WITHOUT erasing the first line (unlike `"w"`, which would have wiped it). Reading back shows both lines in order.

---

## 40. `pathlib` — `.suffix`, `.stem`, `.parent`

**Code:**
```python
from pathlib import Path
p = Path("project") / "data" / "scores.csv"
print(p.suffix)
print(p.stem)
print(p.parent)
```
**First prediction (one small error):** `csv`, `scores`, `project/data` — missing the leading dot on `.suffix`.
**Corrected prediction:** `.csv`, `scores`, `project/data`
**Actual:** correct — `.suffix` always includes the leading `.`; `.stem` is the filename without the extension; `.parent` is the containing folder path.

---

## 41. JSON type-mapping gotcha: `True`/`None`/tuple → `true`/`null`/list

**Code:**
```python
import json
data = {"active": True, "score": None, "tags": ("a", "b")}
s = json.dumps(data)
print(s)
back = json.loads(s)
print(type(back["tags"]))
```
**First prediction (incorrect on both lines):** `'{"active": True, "score": None, "tags": ("a", "b")}'`, `tuple`
**Corrected prediction:** `{"active": true, "score": null, "tags": ["a", "b"]}`, `list`
**Actual:** correct (after fix) — JSON uses lowercase `true`/`null`, never Python's capitalized `True`/`None`. JSON has no tuple type, so the tuple `("a", "b")` becomes a JSON array `["a", "b"]`, and `json.loads()` always converts a JSON array back to a Python `list`, never a `tuple` — that type information is permanently lost in the round trip.

---

## 42. `try`/`except` with multiple specific exception types

**Code:**
```python
def check(n):
    try:
        return 100 / n
    except ZeroDivisionError:
        return "divide by zero error"
    except TypeError:
        return "type error"

print(check(5))
print(check(0))
print(check("hello"))
```
**Predicted:** `20.0`, `divide by zero error`, `type error`
**Actual:** correct — `100/5` succeeds with no exception. `100/0` raises `ZeroDivisionError`, caught by the matching `except`. `100/"hello"` raises `TypeError` (dividing a number by a string is invalid), caught by its own `except`.

---

## 43. `finally` always runs, and runs BEFORE the return value reaches the caller

**Code:**
```python
def process(n):
    try:
        if n < 0:
            raise ValueError("negative not allowed")
        return n * 2
    except ValueError as e:
        print(f"Error: {e}")
        return None
    finally:
        print("cleanup done")

print(process(5))
print(process(-3))
```
**First prediction (two errors):** `25`, `Error: negative not allowed`, `cleanup done`, `None` — wrong arithmetic (`5*2=10`, not `25`) and wrong ordering (assumed `finally` ran after the return value, not before).
**Corrected prediction:**
```
cleanup done
10
Error: negative not allowed
cleanup done
None
```
**Actual:** correct (after fix) — `finally` always runs, and it runs BEFORE the function's `return` value is actually handed to `print()`, even when the `return` is written inside `try` or `except`.

---

## 44. Custom exception class with extra data

**Code:**
```python
class InsufficientFundsError(Exception):
    def __init__(self, requested, available):
        self.requested = requested
        self.available = available
        super().__init__(f"Cannot withdraw {requested}, balance is only {available}")

try:
    raise InsufficientFundsError(150, 100)
except InsufficientFundsError as e:
    print(e)
    print(e.requested)
    print(e.available)
```
**Expected output:**
```
Cannot withdraw 150, balance is only 100
150
100
```
*Note: a second analogous example (`NegativeAgeError`) was explained in `1_theory.md` but not run live by Miraan — he chose to move to the next item instead. Marked here as pending verification, per rule 4g, rather than claimed as confirmed.*

## 45. Type hints are not enforced at runtime
```python
def add(a: int, b: int) -> int:
    return a + b

result = add("3", "4")
print(result)
print(type(result))
```
**Predicted output:** `34`, type `str`. (Correct on first try — Miraan correctly reasoned that Python ignores the `int` hints at runtime and treats `+` between two strings as concatenation, not addition.)
**Actual output:**
```
34
<class 'str'>
```
**Why:** type hints (`a: int`, `-> int`) are never checked by the Python interpreter while the code runs — they are documentation for humans and for static checker tools like `mypy`, not a runtime rule. So `add("3", "4")` runs normally: `a` and `b` are both `str`, and `+` between two strings means join them together (concatenation), giving `"34"`. The result is a `str`, matching neither the hinted parameter types nor the hinted return type. This is a common interview trap — type hints look like a guarantee but guarantee nothing on their own.

## 46. Pydantic `BaseModel` — default print format
```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User(name="Amy", age=30)
print(user)
print(user.name)
```
**Predicted output:** `name="Amy", age=30` then `Amy`. (Right content, but missing the exact format.)
**Actual output (corrected — see note below):**
```
name='Amy' age=30
Amy
```
**Why, and a correction of an earlier documentation mistake:** `BaseModel` defines two separate display methods — `__str__` (used by `print(user)`/`str(user)`) gives the concise format shown above: space-separated `field=value` pairs, no class name, no commas. `__repr__` (used when you type a model instance directly in the REPL, or call `repr(user)`) gives a different, fuller format: `User(name='Amy', age=30)` — with the class name and commas. **This example originally stated the wrong "actual output" here (claimed the `__repr__`-style format for `print(user)`) — this was my error, caught and corrected after example 50's real-run output exposed it. `print()` always uses `__str__`, not `__repr__`.**

## 47. Pydantic `ValidationError` on a bad type
```python
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    name: str
    age: int

try:
    user = User(name="Amy", age="not a number")
except ValidationError as e:
    print(e)
```
**Actual output (run live by Miraan):**
```
1 validation error for User
age
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='not a number', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
```
**Why:** `"not a number"` cannot be converted to a valid integer, so Pydantic raises `ValidationError` at object-creation time, naming the exact field (`age`), the message, the error type code (`int_parsing`), and the actual bad value/type received.

## 48. Pydantic type coercion — numeric string to int
```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User(name="Amy", age="30")
print(user)
print(type(user.age))
```
**Predicted output:** `User(name="Amy", age = 30)`, `int`. (Correct content and type.)
**Actual output (corrected — see note in example 46):**
```
name='Amy' age=30
<class 'int'>
```
**Why:** Pydantic v2's default "lax mode" coerces a numeric string like `"30"` into the real `int` `30`, because the conversion is safe and unambiguous — unlike `"not a number"` in example 47, which has no valid numeric interpretation and fails instead.

## 49. Required vs optional fields, `Optional` vs default
```python
from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    name: str
    age: int = 18
    nickname: Optional[str] = None

u1 = User(name="Amy")
print(u1)

u2 = User(name="Bob", age=25)
print(u2)

u4 = User(age=30)
```
**Predicted output:** `User(name='Amy', age=18, nickname=None)`, `User(name='Bob', age=25, nickname=None)`, and `u4` raises an error. (All correct on content — `age` and `nickname` filled in with their defaults when omitted; `u4` fails because `name` has no default and was never passed.)
**Actual output (corrected — see note in example 46):**
```
name='Amy' age=18 nickname=None
name='Bob' age=25 nickname=None
```
(The `u4 = User(age=30)` line raises `ValidationError` for missing `name`, as predicted.)
**Gotcha caught during this drill:** `Optional[str]` alone, with no explicit `= None`, does NOT make a field skippable in Pydantic v2 — it only allows `None` as a valid value, it is not itself a default. A field like `note: Optional[str]` (no default written) is still required. This changed from Pydantic v1, where `Optional` used to imply a default of `None` automatically.

## 50. `Field()` constraints — real `ValidationError` messages, run from a `.py` file
```python
from pydantic import BaseModel, Field, ValidationError

class User(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(gt=0, le=120)

# Attempt 1: name="A" (too short, min_length=2)
try:
    user = User(name="A", age=25)
    print(user)
except ValidationError as e:
    print("Error 1:", e)

# Attempt 2: age=150 (too high, le=120)
try:
    user = User(name="Amy", age=150)
    print(user)
except ValidationError as e:
    print("Error 2:", e)

# Attempt 3: valid input
user = User(name="Amy", age=25)
print(user)
```
**Predicted output:** Error 1 (name too short), Error 2 (age too high), then a successful print for the valid case. (Correct reasoning on all three — minor wording imprecision on the exact constraint messages, corrected below.)
**Actual output:**
```
Error 1: 1 validation error for User
name
  String should have at least 2 characters [type=string_too_short, input_value='A', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/string_too_short
Error 2: 1 validation error for User
age
  Input should be less than or equal to 120 [type=less_than_equal, input_value=150, input_type=int]
    For further information visit https://errors.pydantic.dev/2.14/v/less_than_equal
name='Amy' age=25
```
**Why:** `min_length=2` rejects `"A"` (1 character) with `string_too_short`. `le=120` ("less than **or equal to**") rejects `150` with `less_than_equal` — note `age=120` exactly would have passed. The final line is the `__str__` format (see example 46's correction) — space-separated, no class name.

**Live Practice Log — real mistake, genuinely useful for interviews:** before this clean run, Miraan tried testing `Field()` constraints (plus `Optional[int]`) by typing a multi-line `class User(BaseModel): ...` directly into the Python REPL (`>>>` prompt), without a blank line after the class body. This caused a `SyntaxError`, because the REPL needs a blank line to know a compound statement block (`class`/`def`/etc.) has ended before accepting the next top-level statement. The much bigger trap: **because the whole multi-line block failed to compile, NONE of it executed — not even the class definition.** This meant `User` still referred to an OLDER class defined earlier in the same session (plain `name: str`, `age: int`, both required, no default) — not the new one with `Field()` and `Optional[int] = 20`. This explained two very confusing-looking follow-up errors:
- `User(name="M", age=None)` → `"Input should be a valid integer"` for `age=None` (made no sense against the intended `Optional[int]`, but matches the old stale class perfectly, since plain `int` never allows `None`).
- `User(name="M")` → `"Field required"` for `age` (again matches the old class, which had no default on `age`).

**Lesson:** a failed multi-line definition in the REPL leaves the previous binding of that name silently in place, with no warning that redefinition failed. **Fix:** write multi-line class definitions in a `.py` file and run with `python3 file.py` instead of typing them into the REPL — a file always either fully runs or fully fails, with no stale-class risk.

## 51. `EmailStr` and `AnyUrl` — special validated types
```python
from pydantic import BaseModel, EmailStr, AnyUrl, ValidationError

class User(BaseModel):
    email: EmailStr
    website: AnyUrl

try:
    u1 = User(email="not-an-email", website="https://example.com")
except ValidationError as e:
    print("Error A:", e)

u2 = User(email="amy@example.com", website="https://example.com")
print(u2.website.host)
```
**Predicted output:** `Error A`, then `example` for the host. (Error prediction correct; host prediction incomplete — missing the `.com` part.)
**Actual output (run live by Miraan):**
```
Error A: 1 validation error for User
email
  value is not a valid email address: An email address must have an @-sign. [type=value_error, input_value='not-an-email', input_type=str]
example.com
```
**Why:** `"not-an-email"` fails `EmailStr`'s format check (delegated to the separate `email-validator` package, hence the generic `value_error` type instead of a Pydantic-native code). `AnyUrl` parses `"https://example.com"` and `.host` correctly returns the full domain `example.com`, not a partial piece — URLs parse as a whole structured value, not just a validated string.

## 52. `SecretStr` — masking sensitive values
```python
from pydantic import BaseModel, SecretStr

class User(BaseModel):
    password: SecretStr

u1 = User(password="ABC")
print(u1)
print(u1.password)
print(u1.password.get_secret_value())
```
**Predicted output:** `password=SecretStr('**********')`, `**********`, `ABC`. (All correct.)
**Actual output (run live by Miraan):**
```
password=SecretStr('**********')
**********
ABC
```
**Why:** `print(u1)` (whole model, `__str__` format) shows the field name plus `SecretStr('**********')` — the type name wrapping the masked placeholder. `print(u1.password)` alone shows just `**********`, no wrapper. `.get_secret_value()` is the explicit way to retrieve the real value — masking only guards against accidental exposure via `print()`/logs, not a real security boundary (the real value is still in memory, retrievable by anyone with code access).

## 53. `list[X]` — validating each list element
```python
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    name: str
    tags: list[str]

u1 = User(name="Amy", tags=["admin", "vip"])
print(u1.tags)

try:
    u2 = User(name="Bob", tags=["admin", 123])
except ValidationError as e:
    print("Error:", e)
```
**Predicted output:** `["admin", "vip"]` and an error located at `tags.1`. (Correct — including the exact error location format.)
**Expected output (based on Pydantic v2's documented error-location format):**
```
['admin', 'vip']
Error: 1 validation error for User
tags.1
  Input should be a valid string [type=string_type, input_value=123, input_type=int]
```
**Why:** `list[str]` validates every element individually — `123` at index `1` (zero-indexed, the second item) fails because it's an `int`, not a `str`. The location format `tags.1` names the field, then the failing index.
**Note:** also clarified — `List[X]` (from `typing`) and `list[X]` (built-in, Python 3.9+) are fully interchangeable in Pydantic v2, no behavioral difference; `list[X]` is the modern preferred style.

## 54. `dict[K, V]` — validating keys and values
```python
from pydantic import BaseModel, ValidationError

class Scoreboard(BaseModel):
    scores: dict[str, int]

s1 = Scoreboard(scores={"Amy": 90, "Bob": 85})
print(s1.scores)

try:
    s2 = Scoreboard(scores={"Amy": 90, "Bob": "eighty-five"})
except ValidationError as e:
    print("Error:", e)
```
**Predicted output:** `{'Amy': 90, 'Bob': 85}` (after correcting the `scores=` formatting mistake) and an error at `scores.Bob` (correctly predicted error-location pattern, naming the model class, not the variable).
**Actual output (run live by Miraan):**
```
{'Amy': 90, 'Bob': 85}
Error: 1 validation error for Scoreboard
scores.Bob
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='eighty-five', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
```
**Why:** same `int_parsing` error type seen in example 47 — `"eighty-five"` has no valid numeric interpretation. The error location `scores.Bob` uses the dict key, same pattern as the list index in example 53, since dict entries are identified by key rather than position.

## 55. `Annotated[Type, Field(...)]` — default written in two places
```python
from typing import Annotated
from pydantic import BaseModel, Field

class UserA(BaseModel):
    age: Annotated[int, Field(gt=0, le=120)] = 18

class UserB(BaseModel):
    age: Annotated[int, Field(gt=0, le=120, default=18)]

class UserC(BaseModel):
    age: Annotated[int, Field(gt=0, le=120, default=18)] = 18

print(UserA().age)
print(UserB().age)
print(UserC().age)
```
**Predicted/expected before running:** `18`, `18`, and uncertainty on `UserC` — guessed it might raise an error for a duplicate default.
**Actual output (run live by Miraan):**
```
18
18
18
```
**Why:** `Field()`'s `default=` and the outer `= value` syntax are two equivalent, interchangeable ways to set a field's default — confirmed by `UserA` and `UserB` both working identically. The expectation that writing the default in BOTH places (`UserC`) would raise a conflict error turned out to be wrong, at least when both values agree — Pydantic accepted it silently with no error. This was verified by actually running the code, not assumed.

## 56. `@field_validator` — custom rule, real wrapped error message
```python
from pydantic import BaseModel, field_validator, ValidationError

class User(BaseModel):
    username: str

    @field_validator("username")
    @classmethod
    def no_spaces(cls, value):
        if " " in value:
            raise ValueError("username must not contain spaces")
        return value

try:
    u1 = User(username="miraan ejaz")
except ValidationError as e:
    print("Error:", e)

u2 = User(username="miraanejaz")
print(u2.username)
```
**Predicted output:** `"username must not contain spaces"` for the error, and `miraanejaz` for `u2`. (Correct content; missing the exact wrapped format, verified below.)
**Actual output (run live by Miraan):**
```
Error: 1 validation error for User
username
  Value error, username must not contain spaces [type=value_error, input_value='miraan ejaz', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/value_error
miraanejaz
```
**Why:** Pydantic wraps a `raise ValueError(...)` from inside a `@field_validator` with a `"Value error, "` prefix and the full structured format (`type=value_error`, input value/type, docs link) — the bare message string alone is never what actually gets shown.

## 57. `@model_validator(mode="after")` — cross-field validation
```python
from pydantic import BaseModel, model_validator, ValidationError

class Booking(BaseModel):
    start_day: int
    end_day: int

    @model_validator(mode="after")
    def check_dates(self):
        if self.end_day <= self.start_day:
            raise ValueError("end_day must be after start_day")
        return self

try:
    b1 = Booking(start_day=10, end_day=5)
except ValidationError as e:
    print("Error:", e)

b2 = Booking(start_day=10, end_day=20)
print(b2)
```
**Predicted output:** error mentioning `end_day must be after start_day`, then the booking printing successfully. (Correct content — format had the same `Booking(start_day:10, end_day:20)` mistake as examples 46/48/49; real format is `start_day=10 end_day=20`.)
**Live correction (this session):** when this drill was answered, Miraan directly pointed out that the explanation had skipped WHY `@field_validator` uses `cls`/`@classmethod` while `@model_validator(mode="after")` uses `self`, and had skipped the other modes (`before`/`plain`/`wrap` for field_validator; `before`/`wrap` for model_validator) entirely. This was a real teaching gap, corrected immediately — see the full mode tables and the `cls`-vs-`self` reasoning now written into `1_theory.md` section 12.10–12.11.

## 58. `@computed_field` — calculated value in output, and a required return type
```python
from pydantic import BaseModel, computed_field

class User(BaseModel):
    first_name: str
    last_name: str

    @computed_field
    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

u = User(first_name="Miraan", last_name="Ejaz")
print(u.full_name)
print(u.model_dump())
print(u.model_dump_json())
```
**Predicted output (first attempt):** `Miraan Ejaz` for `full_name` (correct), but `model_dump()` predicted as `{'first_name': 'Miraan', 'last_name': 'Ejaz'}` — missing `full_name` entirely, which misses the whole point of `@computed_field`.
**Actual output (run live by Miraan, after correction):**
```
Miraan Ejaz
{'first_name': 'Miraan', 'last_name': 'Ejaz', 'full_name': 'Miraan Ejaz'}
{"first_name":"Miraan","last_name":"Ejaz","full_name":"Miraan Ejaz"}
```
**Why:** the entire purpose of `@computed_field` (vs. a plain `@property`) is making the calculated value appear in `model_dump()`/`model_dump_json()` output — a plain `@property` would be completely invisible to both.

**Second test — removing the `-> str` return type annotation:**
```python
@computed_field
@property
def full_name(self):   # no "-> str"
    return f"{self.first_name} {self.last_name}"
```
**Actual output (run live by Miraan):**
```
pydantic.errors.PydanticUserError: Computed field is missing return type annotation or specifying`return_type` to the `@computed_field` decorator(e.g. `@computed_field(return_type=int | str)`)
```
**Why:** verified by real error, not assumed — the return type annotation (or an explicit `return_type=` on `@computed_field(...)`) is REQUIRED, not optional, because Pydantic needs the type to build its internal schema for both serialization and JSON Schema generation. The class fails to even build without it.

## 59. Nested models — a field that is another `BaseModel`
```python
from pydantic import BaseModel, ValidationError

class Address(BaseModel):
    street: str
    city: str

class User(BaseModel):
    name: str
    address: Address

u1 = User(name="Mir", address={"street": "123 Main Street", "city": "Kolkata"})
print(u1)
print(u1.name)
print(u1.address.street)
print(u1.model_dump())

try:
    u2 = User(name="Bob", address={"street": "45 Ralph Lane"})
except ValidationError as e:
    print("Error:", e)
```
**Actual output (run live by Miraan, with his own data):**
```
name='Mir' address=Address(street='123 Main Street', city='Kolkata')
Mir
123 Main Street
{'name': 'Mir', 'address': {'street': '123 Main Street', 'city': 'Kolkata'}}
Error: 1 validation error for User
address.city
  Field required [type=missing, input_value={'street': '45 Ralph Lane'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
```
**Why:** correct on every count, first try. Notice the nested `Address(...)` always prints in class-name-wrapped style even inside the outer model's plain `__str__` line — nested models keep their `__repr__`-style display regardless of the outer print method. The error uses dot-notation (`address.city`) to point into the nested structure, same pattern as list index / dict key errors seen earlier, one level deeper.

## 60. `model_dump()` options — `exclude`, `exclude_none`, `by_alias`
```python
from pydantic import BaseModel, Field, ValidationError
from typing import Optional

class User(BaseModel):
    name: str
    email: str = Field(alias="emailAddress")
    nickname: Optional[str] = None

u = User(name="Amy", emailAddress="amy@example.com")

print(u.model_dump())
print(u.model_dump(exclude={"email"}))
print(u.model_dump(exclude_none=True))
print(u.model_dump(by_alias=True))

try:
    u2 = User(name="Bob", email="bob@example.com")
except ValidationError as e:
    print("Error:", e)
```
**Predicted output:**
```
{'name': 'Amy', 'email': 'amy@example.com', 'nickname': None}
{'name': 'Amy', 'nickname': None}
{'name': 'Amy', 'email': 'amy@example.com'}
{'name': 'Amy', 'emailAddress': 'amy@example.com', 'nickname': None}
```
All four correct on the first real-run attempt. A first prediction attempt wrongly wrapped these dicts in a `User(...)` class-name wrapper — corrected: `model_dump()` returns a plain `dict`, never wrapped in the class name (that wrapper only applies when printing the model instance itself).

**`u2` construction test (run live by Miraan, error wording paraphrased rather than captured verbatim):** constructing with `email="bob@example.com"` (the real attribute name) instead of the alias `emailAddress=` failed with a validation error referencing `emailAddress`, confirming that by default Pydantic requires construction using the alias name, not the attribute name, whenever `Field(alias=...)` is set.

## 61. `model_config`/`ConfigDict` — all six settings, verified in one run
```python
from pydantic import BaseModel, ConfigDict, Field, ValidationError

class UserForbid(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str

class UserAlias(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    email: str = Field(alias="emailAddress")

class UserStrip(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str

class UserFrozen(BaseModel):
    model_config = ConfigDict(frozen=True)
    name: str

class UserStrict(BaseModel):
    model_config = ConfigDict(strict=True)
    age: int

class UserValidateAssign(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    age: int

try:
    UserForbid(name="Amy", city="Lahore")
except ValidationError as e:
    print("Test 1 Error:", e)

u2 = UserAlias(email="amy@example.com")
print("Test 2:", u2)

u3 = UserStrip(name="  Amy  ")
print("Test 3:", repr(u3.name))

u4 = UserFrozen(name="Amy")
try:
    u4.name = "Bob"
except Exception as e:
    print("Test 4 Error:", e)

try:
    UserStrict(age="25")
except ValidationError as e:
    print("Test 5 Error:", e)

u6 = UserValidateAssign(age=25)
try:
    u6.age = "not a number"
except ValidationError as e:
    print("Test 6 Error:", e)
```
**Actual output (run live by Miraan — all six verified, no corrections needed):**
```
Test 1 Error: 1 validation error for UserForbid
city
  Extra inputs are not permitted [type=extra_forbidden, input_value='Lahore', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
Test 2: email='amy@example.com'
Test 3: 'Amy'
Test 4 Error: 1 validation error for UserFrozen
name
  Instance is frozen [type=frozen_instance, input_value='Bob', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/frozen_instance
Test 5 Error: 1 validation error for UserStrict
age
  Input should be a valid integer [type=int_type, input_value='25', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_type
Test 6 Error: 1 validation error for UserValidateAssign
age
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='not a number', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
```
**Why each matters:** Test 5 is the most important contrast to remember — `age="25"` would normally coerce fine into `25` (see example 48), but `strict=True` disables coercion for the WHOLE model, so it fails here with `int_type` instead. Test 4 shows model-wide immutability (`frozen` in `ConfigDict`) vs. a single-field `Field(frozen=True)` from item 5. Test 6 shows that Pydantic does NOT re-validate on reassignment by default — `validate_assignment=True` turns that on.

## 62. `model_validate()`, `model_validate_json()`, `model_copy()` — v2-only methods
```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

data = {"name": "Amy", "age": 25}
u1 = User.model_validate(data)
print(u1)

json_text = '{"name": "Amy", "age": 25}'
u2 = User.model_validate_json(json_text)
print(u2)

u3 = User(name="Amy", age=25)
u4 = u3.model_copy(update={"age": 26})
print(u3.age)
print(u4.age)
```
**Verified real output (confirmed 2026-12-10):**
```
name='Amy' age=25
name='Amy' age=25
25
26
```
**Why:** `model_validate()` builds a model from an existing Python object (here a dict) — functionally equivalent to `User(**data)` for a flat dict with valid-identifier keys, but without the Python keyword-unpacking restriction, and additionally able to accept non-dict objects (ORM rows) via `from_attributes=True`. `model_validate_json()` parses JSON text and validates it in one step. `model_copy(update={...})` creates an independent copy with only the specified field changed — the original (`u3.age`) stays `25`, only the copy (`u4.age`) becomes `26`.

## 63. Discriminated unions — `Union` + `Field(discriminator=...)`
```python
from typing import Literal, Union
from pydantic import BaseModel, Field

class Cat(BaseModel):
    pet_type: Literal["cat"]
    meow_volume: int

class Dog(BaseModel):
    pet_type: Literal["dog"]
    bark_volume: int

class Household(BaseModel):
    pet: Union[Cat, Dog] = Field(discriminator="pet_type")

h1 = Household(pet={"pet_type": "cat", "meow_volume": 5})
print(h1.pet)

h2 = Household(pet={"pet_type": "dog", "bark_volume": 8})
print(h2.pet)

try:
    h3 = Household(pet={"pet_type": "fish", "meow_volume": 5})
except Exception as e:
    print("Error:", e)
```
**Real output:**
```
pet_type='cat' meow_volume=5
pet_type='dog' bark_volume=8
Error: 1 validation error for Household
pet.cat.pet_type
  Input should be 'cat' [type=literal_error, input_value='fish', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/literal_error
pet.dog.pet_type
  Input should be 'dog' [type=literal_error, input_value='fish', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/literal_error
```
**Live Practice Log — prediction vs reality:** predicted `print(h1.pet)` as a dict-style output (`{'pet_type': 'cat', 'meow_volume': 5}`). Real output follows the already-learned `BaseModel.__str__` format instead — space-separated, no braces, no class name (`pet_type='cat' meow_volume=5`) — because `h1.pet` is a `Cat` object, not a dict. Same correction pattern as examples 46/48/49.
**Why the error shows both branches:** `"fish"` doesn't match either `Literal["cat"]` or `Literal["dog"]`, so Pydantic reports the failure for BOTH candidate shapes (`pet.cat.pet_type` and `pet.dog.pet_type`). This dual-branch reporting is the clear-error benefit of a discriminated union over a plain Union, which can produce messier combined errors when guessing between many types.

## 64. `model_json_schema()` — JSON Schema generation, dict vs JSON text
```python
from pydantic import BaseModel, Field
import json

class Cat(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    meow: int

schema = Cat.model_json_schema()
print(schema)
print(json.dumps(schema, indent=2))

w = Cat(name="Tom", meow=3)
print(w.model_json_schema() == Cat.model_json_schema())
```
**Real output (first two prints):**
```
{'properties': {'name': {'maxLength': 50, 'minLength': 1, 'title': 'Name', 'type': 'string'}, 'meow': {'title': 'Meow', 'type': 'integer'}}, 'required': ['name', 'meow'], 'title': 'Cat', 'type': 'object'}
{
    "properties": {
        "name": {
            "maxLength": 50,
            "minLength": 1,
            "title": "Name",
            "type": "string"
        },
        "meow": {
            "title": "Meow",
            "type": "integer"
        }
    },
    "required": [
        "name",
        "meow"
    ],
    "title": "Cat",
    "type": "object"
}
```
**Verified real output (confirmed 2026-12-10):**
```
True
```
**Why:** `model_json_schema()` is called on the CLASS, not an instance — no real data values are needed, since the schema only describes field names/types/constraints, all known from the class definition alone. It is decorated as a `@classmethod`, so calling it via an instance (`w.model_json_schema()`) or via the class (`Cat.model_json_schema()`) resolves to the exact same method bound to the exact same class, giving byte-for-byte identical output — the instance's actual field values play no role at all. `model_json_schema()` itself returns a Python `dict` (confirmed by the first `print`, no quotes around the outer braces in a JSON-text sense); `json.dumps(schema, indent=2)` is the separate serialization step that turns that dict into real, readable JSON text (the second `print`).

## 65. `TypeAdapter` — validating a plain type with no `BaseModel` class
```python
from pydantic import TypeAdapter

int_list_adapter = TypeAdapter(list[int])

print(int_list_adapter.validate_python([1, 2, 3]))
print(int_list_adapter.validate_python(["1", "2", "3"]))
try:
    print(int_list_adapter.validate_python([1, "abc", 3]))
except Exception as e:
    print("Error:", e)
print(int_list_adapter.json_schema())
```
**Real output:**
```
[1, 2, 3]
[1, 2, 3]
Error: 1 validation error for list[int]
1
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='abc', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
{'items': {'type': 'integer'}, 'type': 'array'}
```
**Why each result:**
- `[1, 2, 3]` → unchanged, already valid ints.
- `["1", "2", "3"]` → coerced to `[1, 2, 3]`, the same lax-mode string-to-int coercion already seen in `BaseModel` (example 48), now applied to a plain list with no model class involved at all.
- `[1, "abc", 3]` → fails specifically at index `1` — the error path `1` is the list index, same dot/index-notation pattern already seen for nested models and list fields inside `BaseModel`.
- `.json_schema()` returns `{"type": "array", "items": {"type": "integer"}}` — structurally different from `model_json_schema()`'s `{"type": "object", "properties": {...}, "required": [...]}` (example 64), because a plain list has no field names, just a repeated element type, while a model has named fields.

## 66. `basicConfig()` vs `getLogger(__name__)` — root logger vs named logger
```python
import logging

logging.basicConfig(level=logging.INFO)
logging.info("quick script message")

logger = logging.getLogger(__name__)
logger.info("real production-style message")
```
**Real output (run directly as `practice.py`):**
```
INFO:root:quick script message
INFO:__main__:real production-style message
```
**Why:** `logging.info(...)` (called directly on the `logging` module, no `getLogger()` call) implicitly uses the root logger, which `basicConfig()` configured — hence `root` in the output. `logger = logging.getLogger(__name__)` creates/fetches a logger named after the current module; since this file was RUN DIRECTLY (not imported), `__name__` equals the literal string `"__main__"`, not the filename `"practice"` — hence `__main__` in the second line's output, not `logger` (the variable name) or `practice` (the filename).

## 67. Logger caching — same name always returns the same object
```python
import logging

root1 = logging.getLogger()
root2 = logging.getLogger()
print(root1 is root2)

logger_a = logging.getLogger("practice")
logger_b = logging.getLogger("practice")
print(logger_a is logger_b)
```
**Real output:**
```
True True
```
**Why:** `logging.getLogger(name)` caches logger objects internally by name. Calling it again with the exact same name (or no name at all, which means "the root logger") always returns the SAME object, never creates a duplicate — proven here with `is` (identity check), not `==` (equality check).

## 68. Level filtering — `.setLevel()` hides lower-severity messages
```python
import logging

logger = logging.getLogger("mylogger")
logger.setLevel(logging.WARNING)

logger.debug("this is a debug message")
logger.info("this is an info message")
logger.warning("this is a warning message")
logger.error("this is an error message")
```
**Real output:**
```
WARNING:mylogger:this is a warning message
ERROR:mylogger:this is an error message
```
**Why:** `logger.setLevel(logging.WARNING)` sets the minimum level to 30. `debug` (10) and `info` (20) are both below 30, so they're dropped silently — no output, no error, nothing. `warning` (30) and `error` (40) both meet or exceed the minimum, so they print, using the default `LEVEL:LOGGERNAME:MESSAGE` fallback format (the "handler of last resort") since no explicit `Handler`/`Formatter` was attached yet.

## 69. Handlers + `Formatter` — two independent per-handler level checks
```python
import logging

logger = logging.getLogger("myapp")
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("app.log")
file_handler.setLevel(logging.WARNING)

formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)

logger.debug("debug message")
logger.warning("warning message")
```
**Real output — console:**
```
2026-12-09 18:41:39,751 - myapp - DEBUG - debug message
2026-12-09 18:41:39,751 - myapp - WARNING - warning message
```
**Real output — `app.log` file contents:**
```
2026-12-09 18:41:39,751 - myapp - WARNING - warning message
```
**Why:** both messages pass the LOGGER's own level check first (`DEBUG`=10, so everything passes through to the handlers). Then each handler independently checks the SAME message against its OWN level: `console_handler` (`DEBUG`=10) accepts both, so both print to console. `file_handler` (`WARNING`=30) rejects `debug message` (10 < 30) but keeps `warning message` (30 >= 30) — proving with real data that handler-level filtering is independent per handler, not an all-or-nothing rule across all handlers.
**Live Practice Log — extra questions asked and answered live:** "does FileHandler create a new file?" — yes, automatically, if it doesn't already exist (and appends if it does). "is the logger's name different from the FileHandler's filename?" — yes, completely unrelated strings: the logger name (`"myapp"`) labels WHO is logging; the FileHandler's filename (`"app.log"`) is WHERE the file is saved on disk. "`force=True` in `basicConfig()`?" — `basicConfig()` only takes effect on its first call per program; `force=True` removes existing root-logger handlers first so a later call actually takes effect (useful in notebooks/REPLs where it may have silently run once already).

## 70. `logger.exception()` — auto-capturing a full traceback
```python
import logging

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        logger.exception("division failed")

divide(10, 0)
```
**Real output:**
```
ERROR - division failed
Traceback (most recent call last):
  File "/home/miraan/MiraanLearning/Learning/practice.py", line 13, in divide
    return a/b
           ~^~
ZeroDivisionError: division by zero
```
**Why:** `logger.exception(msg)` is equivalent to `logger.error(msg, exc_info=True)` — besides logging the given message at `ERROR` level, it automatically attaches the current exception's traceback, since it was called from inside the `except ZeroDivisionError:` block where Python still has that exception active. A plain `logger.error("division failed")` with no `exc_info` would have produced only the first line, with the entire traceback below it lost.

## 71. Propagation — duplicate output, and the `.propagate = False` fix
```python
import logging

logging.basicConfig(level=logging.INFO)   # attaches ONE handler to the ROOT logger

logger = logging.getLogger("myapp")
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())   # ALSO attaches a handler directly to "myapp"

logger.info("this is a test message")
```
**Expected output (verified correct by Miraan running it himself; 2 lines):**
```
this is a test message
this is a test message
```
**Why duplicated:** the message passes `"myapp"`'s own level check, so `"myapp"`'s own `StreamHandler` prints it once. Then, because `.propagate` is `True` by default, the SAME message also travels up to the root logger, which has its OWN separate `StreamHandler` (created invisibly by `basicConfig()`) — root's handler prints it again. Two handlers in the chain for this one message = two printed lines.

**The fix:**
```python
import logging

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("myapp")
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())
logger.propagate = False   # stop forwarding to root

logger.info("this should only print once now")
```
**Expected output (verified correct by Miraan running it himself; 1 line):**
```
this should only print once now
```
**Why only once:** `.propagate = False` stops `"myapp"`'s message from ever reaching root's handler. Only `"myapp"`'s own `StreamHandler` runs — a single handler in the whole chain always produces exactly one output.
**Live Practice Log — extra scenarios asked and answered live:** "what if a logger has no handler of its own?" — it still works via propagation; if root (or some ancestor) has a handler, the message prints once through that handler instead; if nothing anywhere in the chain has a handler, Python's `logging.lastResort` fallback (example 68) activates. "what if multiple named loggers exist?" — `basicConfig()` creates exactly ONE handler, attached to root only, not one per logger; several different named loggers with no handlers of their own can all funnel into that same single root handler via propagation.

## 72. `RotatingFileHandler` — automatic log file rotation
```python
from logging.handlers import RotatingFileHandler
import logging

logger = logging.getLogger("myapp")
logger.setLevel(logging.INFO)

rotating_handler = RotatingFileHandler("rotating_app.log", maxBytes=200, backupCount=2)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
rotating_handler.setFormatter(formatter)
logger.addHandler(rotating_handler)

for i in range(20):
    logger.info(f"log message number {i}")
```
**Real output — three separate files found after running:**

`rotating_app.log` (active file):
```
2026-12-09 20:13:28,149 - INFO - log message number 18
2026-12-09 20:13:28,149 - INFO - log message number 19
```

`rotating_app.log.1` (most recent backup):
```
2026-12-09 20:13:28,148 - INFO - log message number 15
2026-12-09 20:13:28,149 - INFO - log message number 16
2026-12-09 20:13:28,149 - INFO - log message number 17
```

`rotating_app.log.2` (oldest backup still kept):
```
2026-12-09 20:13:28,148 - INFO - log message number 12
2026-12-09 20:13:28,148 - INFO - log message number 13
2026-12-09 20:13:28,148 - INFO - log message number 14
```
**Why:** `maxBytes=200` forces rotation every time the active file approaches ~200 bytes, renaming it to `.1` (pushing any existing `.1` to `.2`, and so on) and starting a fresh empty active file. `backupCount=2` keeps only the 2 most recent backups — messages `0`–`11` were in older backups that existed briefly but got deleted automatically once newer rotations pushed them past the `backupCount` limit. Numbering convention: `.1` = most recent backup, `.2` = next-oldest, higher number = older backup; the no-suffix active file always holds the newest messages.

## 73. `argparse` — positional vs optional arguments, with a default
```python
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("name")
parser.add_argument("--age", type=int, default=18)
args = parser.parse_args()

print(args.name)
print(args.age)
```
**Real output — `python3 practice.py Miraan --age 25`:**
```
Miraan
25
```
**Real output — `python3 practice.py Miraan` (no `--age` given):**
```
Miraan
18
```
**Why:** `name` is a positional argument (no dashes in its definition), so it's required and read in order. `--age` is an optional argument (dashes in its definition), read by flag name rather than position, and falls back to `default=18` whenever `--age` isn't supplied on the command line — the same default-value concept already learned for function parameters, applied here to CLI arguments instead.

## 74. `required=`, `choices=`, `action="store_true"`, `nargs="+"`
```python
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--env", required=True, choices=["dev", "prod"])
parser.add_argument("--verbose", action="store_true")
parser.add_argument("--tags", nargs="+")
args = parser.parse_args()

print(args.env)
print(args.verbose)
print(args.tags)
```
**Real output — `python3 practice.py --env dev --verbose --tags red blue green`:**
```
dev
True
['red', 'blue', 'green']
```
**Real output — `python3 practice.py --env staging`:**
```
usage: Cal [-h] --env {dev,prod} [--verbose] [--tags TAGS [TAGS ...]]
Cal: error: argument --env: invalid choice: 'staging' (choose from dev, prod)
```
**Real output — `python3 practice.py` (nothing given):**
```
usage: Cal [-h] --env {dev,prod} [--verbose] [--tags TAGS [TAGS ...]]
Cal: error: the following arguments are required: --env
```
**Why:** `choices=["dev", "prod"]` makes `argparse` reject `"staging"` automatically, no manual `if` check needed. `required=True` forces `--env` to be supplied even though `--` syntax normally implies optional — omitting it is also auto-rejected. `action="store_true"` means `--verbose`'s mere presence sets it `True`, with no value typed after it. `nargs="+"` collects every value after `--tags` into one list, until the next `--flag` or the end of the command.

## 75. Worked example — calculator CLI, plus a real shell-globbing bug
```python
import argparse

parser = argparse.ArgumentParser(prog="Calculator", description="This is a calculator")

parser.add_argument('first', help="This is first number", type=int)
parser.add_argument('second', help="This is second number", type=int)
parser.add_argument('operation', help="This is the operation")

args = parser.parse_args()

first, second, operation = args.first, args.second, args.operation

if operation == '+':
    print(f"{first} + {second} = {first+second}")
elif operation == '-':
    print(f"{first} - {second} = {first-second}")
else:
    print("Invalid operation")
```
**Real output — `python3 practice.py 5 3 +`:**
```
5 + 3 = 8
```
**Real output — `python3 practice.py 5 3 -`:**
```
5 - 3 = 2
```
**Real output — `python3 practice.py 5 3 *` (unquoted asterisk):**
```
usage: Calculator [-h] first second operation
Calculator: error: unrecognized arguments: 01_TOPICS 02_DAILY 03_PROJECTS 04_INTERVIEW_PREP 05_REVISION 06_RESOURCES CLAUDE.md NotesMiraan README.md __pycache__ _archive practice.py practice2.py requirements.txt rotating_app.log rotating_app.log.1 rotating_app.log.2 section4_code_generation_guide (1).html venv
```
**Live Practice Log — "break it on purpose," a real shell-level gotcha:** the third run never sends the character `*` to Python at all. Bash (the terminal shell) sees the unquoted `*` BEFORE launching Python, treats it as a wildcard matching every file/folder in the current directory, and silently expands it into that entire file listing — this is **shell globbing**, independent of Python entirely. By the time `argparse` runs, `sys.argv` already contains every real filename instead of the literal `*`, so `argparse` correctly reports them all as unrecognized extra arguments. **The fix:** quote it — `python3 practice.py 5 3 "*"` — so bash treats `*` as a literal character instead of expanding it.

## 76. Functions as first-class objects
```python
def greet():
    return "Hello!"

say_hello = greet
print(say_hello)
print(say_hello())

def shout(text):
    return text.upper() + "!"

def run_twice(func, value):
    return func(value) + " " + func(value)

print(run_twice(shout, "hi"))
```
**Real output:**
```
<function greet at 0x...>
Hello!
HI! HI!
```
**Why:** `say_hello = greet` (no parentheses) stores the function OBJECT itself, not its result — proven by `print(say_hello)` showing a function object, not a string. `run_twice(shout, "hi")` works because `shout` is passed in as a plain value, then CALLED from inside `run_twice` via `func(value)` — the caller decides when to actually invoke it.

## 77. Closures — an inner function remembering an outer variable
```python
def make_multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

times3 = make_multiplier(3)
times5 = make_multiplier(5)

print(times3(10))
print(times5(10))
```
**Real output:**
```
30
50
```
**Why:** `multiply` is a closure — it captures `factor` from `make_multiplier`'s scope and keeps it alive even after `make_multiplier` has already finished running and returned. `times3` and `times5` each independently hold their OWN captured `factor` (`3` and `5`), proven by the two different correct results.

## 78. The `@decorator` syntax — `@my_decorator` as shorthand for `say_hello = my_decorator(say_hello)`
```python
def my_decorator(func):
    def wrapper():
        print("Before the function runs")
        func()
        print("After the function runs")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
```
**Real output:**
```
Before the function runs
Hello!
After the function runs
```
**Why:** `@my_decorator` makes Python run `say_hello = my_decorator(say_hello)` right after `say_hello` is defined — `my_decorator` runs once, receiving the original `say_hello` as `func`, and returns `wrapper` (a closure that remembers `func`). The name `say_hello` is then reassigned to mean `wrapper`. Calling `say_hello()` afterward really calls `wrapper()`, which runs its three steps in order: print "Before...", call the real original function (`func()`, printing "Hello!"), print "After...".
**Live Practice Log — questions asked and answered live:** "is wrapper's name required to be `wrapper`?" — no, it's an arbitrary identifier, any valid name works identically. "does the name after `@` have to match the decorator's real name?" — yes, but only because `@name` literally uses the function called `name`, same as calling it anywhere else in code; it's ordinary name resolution, not a special decorator rule. "is `wrapper` the same as a closure?" — related, not identical: closure is the general mechanism (any nested function capturing an outer variable, e.g. example 77's `multiply`), `wrapper` is just the conventional name for the closure used specifically inside a decorator.

## 79. `*args`/`**kwargs` in the wrapper — a decorator that works on ANY function
```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before the function runs")
        result = func(*args, **kwargs)
        print("After the function runs")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

print(add(3, 5))
```
**Real output:**
```
Before the function runs
After the function run
8
```
**Why:** `add(3, 5)` really calls `wrapper(3, 5)`. `*args` in `wrapper`'s parameters COLLECTS `(3, 5)` into a tuple. `func(*args, **kwargs)` UNPACKS that tuple back into separate arguments, calling the real `add(3, 5)` — same `*`, opposite direction depending on definition vs call. `result = func(*args, **kwargs)` saves the real function's answer (`8`); `return result` hands that exact value back to the caller. `8` prints last because `print(add(3, 5))` only prints once `wrapper` has fully finished running and returned.
**Live Practice Log — questions asked and answered live:** "can the same decorator be reused on different functions?" — yes, each `@my_decorator` use creates a separate `wrapper` closure remembering its own `func`. "does the decorator need to know what each function does?" — no, `wrapper` treats `func` as a black box, just calling it and returning whatever it gives back, with zero awareness of its internal logic — this is exactly why one decorator works across unrelated functions.

## 80. `functools.wraps` — fixing a decorator's identity confusion
```python
import functools

def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def add(a, b):
    """Adds two numbers together."""
    return a + b

print(add.__name__)
print(add.__doc__)
```
**Real output — WITH `@functools.wraps(func)`:**
```
add
Adds two numbers together.
```
**Real output — WITHOUT `@functools.wraps(func)` (that line removed):**
```
wrapper
None
```
**Why:** after decoration, `add` actually IS `wrapper` underneath. Without `functools.wraps`, `wrapper`'s OWN metadata (`__name__="wrapper"`, `__doc__=None`) leaks through when checking `add.__name__`/`add.__doc__`. `functools.wraps(func)` copies the real original function's `__name__` and `__doc__` onto `wrapper`, so the identity checks correctly report `"add"` and its real docstring instead. The actual calculation works identically either way — this fix is purely about identity/metadata, not behavior.

## 81. Decorator factories — `@repeat(3)`, a decorator with its own argument
```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Miraan")
```
**Real output:**
```
Hello, Miraan!
Hello, Miraan!
Hello, Miraan!
```
**Why:** three nested layers run in order. `repeat(3)` runs first, remembers `times=3` via closure, and returns `decorator`. `@repeat(3)` then applies that returned `decorator` to `greet`, exactly like a normal decorator: `greet = decorator(greet)`. `decorator(greet)` builds `wrapper`, which remembers BOTH `func=greet` and `times=3` (two closure levels deep). Calling `greet("Miraan")` now runs `wrapper`'s loop, calling the real `greet("Miraan")` exactly `times` (3) times.

## 82. Stacking multiple decorators — order of execution
```python
def decorator_a(func):
    def wrapper(*args, **kwargs):
        print("A: before")
        result = func(*args, **kwargs)
        print("A: after")
        return result
    return wrapper

def decorator_b(func):
    def wrapper(*args, **kwargs):
        print("B: before")
        result = func(*args, **kwargs)
        print("B: after")
        return result
    return wrapper

@decorator_a
@decorator_b
def say_hi():
    print("Hi!")

say_hi()
```
**Real output:**
```
A: before
B: before
Hi!
B: after
A: after
```
**Why:** `@decorator_a` + `@decorator_b` stacked means `say_hi = decorator_a(decorator_b(say_hi))` — `decorator_b` (closer to the function) wraps FIRST (becomes the innermost layer), `decorator_a` wraps that result SECOND (becomes the outermost layer). Calling `say_hi()` really calls `wrapper_a()`, which prints "A: before" then calls into `wrapper_b()` (pausing until it returns), which prints "B: before" then calls the real `say_hi()` (printing "Hi!"), then resumes to print "B: after," returning control back to `wrapper_a`, which resumes to print "A: after." Outside-in on the way in, inside-out on the way back — the two "before" lines and two "after" lines appear in exactly reversed order relative to each other.

## 83. Putting it all together — factory + `*args`/`**kwargs` + `functools.wraps` combined
```python
import functools

def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(2)
def add(a, b):
    """Adds two numbers."""
    return a + b

print(add(3, 5))
print(add.__name__)
```
**Real output:**
```
8
add
```
**Why:** `repeat(2)` builds `decorator` remembering `times=2`; `@repeat(2)` applies it to `add`, building `wrapper` — a closure remembering BOTH `func=add` and `times=2`, with `functools.wraps(func)` ensuring `wrapper.__name__` still correctly reports `"add"`. `wrapper(*args, **kwargs)` receives `(3, 5)`, loops twice calling the real `add(3, 5)` each time, keeping only the LAST result (`8`, same both times since inputs don't change) — note the loop genuinely runs twice, but `add` itself has no `print()` inside it, so both calls are silent; only the single OUTER `print(add(3, 5))` shows the final returned value once. `add.__name__` correctly shows `"add"`, not `"wrapper"`, confirming `functools.wraps` still works correctly even nested inside a decorator factory.

## 84. `os.getenv` — safe environment variable reading, with and without a default
```python
import os

print(os.getenv("MY_SECRET_KEY"))
print(os.getenv("MY_SECRET_KEY", "default_value"))
```
**Real output (with `MY_SECRET_KEY` not set anywhere):**
```
None
default_value
```
**Why:** `os.getenv(key)` with no `default` given falls back to `None` when the variable doesn't exist in the operating system's environment. `os.getenv(key, "default_value")` returns the literal fallback string instead, since a default was explicitly provided. Unlike `os.environ[key]` (bracket indexing), which raises `KeyError` on a missing key, `os.getenv` never crashes — same safety idea as `dict.get()` vs direct `dict[key]` indexing, learned much earlier.

## 85. Build — Contact Book CLI (Day 2's project, full working code)
Saved at `03_PROJECTS/pass1/day02_contact_book/contacts.py`. Combines `argparse` + Pydantic + JSON file I/O + `logging` + `os.getenv` into one real program.
```python
import argparse
import json
import logging
import os
from pydantic import BaseModel, EmailStr, ValidationError
from typing import Optional

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s %(filename)s %(name)s %(levelname)s %(lineno)s %(message)s")
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)

class Contact(BaseModel):
    name: str
    phone: str
    email: Optional[EmailStr] = None

CONTACTS_FILE = os.getenv("CONTACTS_FILE", "contacts.json")

def load_contacts():
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.read()
        return json.loads(contacts)
    except FileNotFoundError:
        return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f)

def add_contact(args):
    try:
        new_contact = Contact(name=args.name, phone=args.phone, email=args.email)
    except ValidationError as e:
        print(f"Error: {e}")
        return
    contacts = load_contacts()
    contacts.append(new_contact.model_dump())
    save_contacts(contacts)
    logger.info("Contact saved")
    print("Contact saved")

def list_contacts(args):
    contacts = load_contacts()
    if contacts:
        for contact in contacts:
            print(contact)
    else:
        print("No contacts found")

def delete_contact(args):
    contacts = load_contacts()
    new_contacts = []
    for contact in contacts:
        if contact.get("name") == args.name:
            logger.info(f"Contact {args.name} deleted")
            print(f"Contact {args.name} deleted")
            continue
        new_contacts.append(contact)
    if len(contacts) == len(new_contacts):
        print("Not found")
    save_contacts(new_contacts)

def search_contacts(args):
    contacts = load_contacts()
    queried_contacts = []
    for contact in contacts:
        if args.query.lower() in contact.get("name").lower():
            queried_contacts.append(contact)
    if queried_contacts:
        for contact in queried_contacts:
            print(contact)
    else:
        print("Not found")

def main():
    parser = argparse.ArgumentParser(prog="ContactBook", description="A simple contact book CLI")
    parser.add_argument("action", choices=["add", "list", "delete", "search"])
    parser.add_argument("--name")
    parser.add_argument("--phone")
    parser.add_argument("--email")
    parser.add_argument("--query")
    args = parser.parse_args()

    if args.action == "add":
        add_contact(args)
    elif args.action == "list":
        list_contacts(args)
    elif args.action == "delete":
        delete_contact(args)
    elif args.action == "search":
        search_contacts(args)

if __name__ == "__main__":
    main()
```
**Real output — full "done when" test:**
```
$ python3 contacts.py add --name Miraan --phone 9876543210 --email miraan@test.com
Contact saved

$ python3 contacts.py add --name Amy --phone 1234567890
Contact saved

$ python3 contacts.py list
{'name': 'Miraan', 'phone': '9876543210', 'email': 'miraan@test.com'}
{'name': 'Amy', 'phone': '1234567890', 'email': None}

$ python3 contacts.py search --query mir
{'name': 'Miraan', 'phone': '9876543210', 'email': 'miraan@test.com'}

$ python3 contacts.py delete --name Amy
Contact Amy deleted

$ python3 contacts.py list
{'name': 'Miraan', 'phone': '9876543210', 'email': 'miraan@test.com'}

$ python3 contacts.py add --name Bad --phone 123 --email "not-an-email"
Error: 1 validation error for Contact
email
  value is not a valid email address: An email address must have an @-sign. [type=value_error, input_value='not-an-email', input_type=str]
```
**Why this proves the design works:** add/list/search/delete all function correctly together on real persisted JSON data, and invalid input (a malformed email) is rejected cleanly by Pydantic with no crash — exactly the "validate at the boundary" pattern taught throughout the Pydantic section, now applied in a real multi-command program.

## 86. Build — Data Cleaning Tool (Day 3's integration project, full working code)
Saved at `03_PROJECTS/integration/day03_data_cleaning/day03_data_cleaning.py`. Combines Pydantic + `argparse` + `logging` + JSON file I/O + whole-record deduplication (item 20) into one real program.
```python
import argparse
import json
import logging
from pydantic import BaseModel, EmailStr, ValidationError, Field

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s %(filename)s %(levelname)s %(name)s %(lineno)s %(message)s"
)
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)


class CleanRecord(BaseModel):
    name: str = Field(min_length=1)
    email: EmailStr
    age: int


def load_records(path):
    with open(path, "r") as f:
        data = json.load(f)
    return data


def save_records(records, path):
    with open(path, "w") as f:
        json.dump(records, f, indent=2)


def clean_record(raw):
    raw["name"] = raw.get("name").strip()
    if "email" in raw:
        raw["email"] = raw.get("email").lower()
    return raw


def remove_duplicates(records):
    seen = set()
    unique_records = []
    for record in records:
        record_string = json.dumps(record, sort_keys=True)
        if record_string in seen:
            continue
        seen.add(record_string)
        unique_records.append(record)
    return unique_records


def process(records, strict):
    cleaned = []
    valid_count = 0
    invalid_count = 0
    for raw in records:
        fixed = clean_record(raw)
        try:
            validated = CleanRecord(**fixed)
            cleaned.append(validated.model_dump())
            valid_count += 1
        except ValidationError as e:
            logger.info(f"Invalid record: {fixed} — {e}")
            if strict:
                invalid_count += 1
                continue
            fixed["_invalid"] = True
            cleaned.append(fixed)
            invalid_count += 1
    return cleaned, valid_count, invalid_count


def main():
    parser = argparse.ArgumentParser(description="Clean a messy JSON dataset")
    parser.add_argument("input_file")
    parser.add_argument("output_file")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    records = load_records(args.input_file)
    records = remove_duplicates(records)
    cleaned, valid_count, invalid_count = process(records, args.strict)
    save_records(cleaned, args.output_file)
    logger.info(
        f"Done: {valid_count} valid, {invalid_count} invalid/flagged, {len(cleaned)} total saved"
    )


if __name__ == "__main__":
    main()
```
**Input — `messy_data.json`:**
```json
[
  {"name": "  Amy Smith  ", "email": "AMY@TEST.COM", "age": 25},
  {"name": "Bob Jones", "email": "bob@test.com", "age": "30"},
  {"name": "Bob Jones", "email": "bob@test.com", "age": "30"},
  {"name": "Cara Lee", "email": "not-an-email", "age": 28},
  {"name": "", "email": "dan@test.com", "age": 40},
  {"name": "Eve Adams", "age": 35}
]
```
**Real output — `python3 day03_data_cleaning.py messy_data.json cleaned.json`:**
```
2026-12-12 15:40:33,412 day03_data_cleaning.py INFO __main__ 82 Invalid record: {'name': 'Cara Lee', 'email': 'not-an-email', 'age': 28} — 1 validation error for CleanRecord
email
  value is not a valid email address: An email address must have an @-sign. [type=value_error, input_value='not-an-email', input_type=str]
2026-12-12 15:40:33,413 day03_data_cleaning.py INFO __main__ 82 Invalid record: {'name': '', 'email': 'dan@test.com', 'age': 40} — 1 validation error for CleanRecord
name
  String should have at least 1 character [type=string_too_short, input_value='', input_type=str]
2026-12-12 15:40:33,413 day03_data_cleaning.py INFO __main__ 82 Invalid record: {'name': 'Eve Adams', 'age': 35} — 1 validation error for CleanRecord
email
  Field required [type=missing, input_value={'name': 'Eve Adams', 'age': 35}, input_type=dict]
2026-12-12 15:40:33,413 day03_data_cleaning.py INFO __main__ 105 Done: 2 valid, 3 invalid/flagged, 5 total saved
```
**Real output — same command with `--strict`:**
```
... (same 3 validation errors logged) ...
Done: 2 valid, 3 invalid/flagged, 2 total saved
```
**Why this proves the design works:** 6 messy records → duplicate removed → 5 unique → 2 pass validation cleanly, 3 fail for three DIFFERENT real reasons (invalid email format, empty name, missing required field) — all caught by Pydantic without crashing. Default mode keeps all 5 (3 flagged `"_invalid": true`); `--strict` mode keeps only the 2 valid ones. This is the exact "fail-open vs fail-closed" choice real data pipelines make, now implemented and tested with real data.
