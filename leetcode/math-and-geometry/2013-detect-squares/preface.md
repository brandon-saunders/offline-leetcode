# Preface: 2013. Detect Squares

> **Topic:** `math-and-geometry` · **Difficulty:** Medium · **Core Pattern:** Diagonal Enumeration + Hash Map Frequency Counting

---

## 1. Prerequisites & Core Concepts

### Hash Map Frequency Table (Point Multiplicities)
- **What it is:** A dictionary mapping each distinct coordinate tuple `(x, y)` to how many times it has been added to the stream.
- **How it works:** Because duplicate points count as distinct stored occurrences, storing counts instead of raw point lists compresses `n` points into `u ≤ n` unique keys and lets you look up the multiplicity of any required corner `(cx, cy)` in `O(1)` expected time.
- **Key operations & costs:**
  - `add([x, y])`: convert to immutable tuple `(x, y)` and increment count → `O(1)` expected.
  - `frequencies.get((cx, cy), 0)`: query multiplicity of a companion corner without inserting a missing key → `O(1)` expected.
  - Iterate over all distinct stored points `.items()`: `O(u)` where `u` is the number of unique coordinates added so far.
- **Python toolkit:** No standard-library imports are needed—only Python built-ins:
  - `dict` with `tuple(point)` keys (lists are unhashable in Python, so `[x, y]` must be converted to `(x, y)`).
  - `d.get((cx, cy), 0)` is **strictly safer** than `collections.defaultdict(int)` here: accessing a missing key via `defaultdict[(a, y)]` while iterating `for (a, b), copies in d.items():` inserts a new key mid-loop and raises `RuntimeError: dictionary changed size during iteration`.

### Axis-Aligned Square Geometry & Rule of Product
- **What it is:** An axis-aligned square has all edges parallel to the x- and y-axes and equal side lengths `s > 0`.
- **How it works:** Fixing one corner `(x, y)` and its diagonally opposite corner `(a, b)` completely determines the other two corners: `(a, y)` and `(x, b)`. A pair `(x, y)` and `(a, b)` forms a valid positive-area axis-aligned square if and only if `a != x` and `|a - x| == |b - y|`. By the combinatorial rule of product, the number of distinct triples of stored points forming this square is `count(a, b) × count(a, y) × count(x, b)`.

---

## 2. Problem Reframing
- **In plain English:** Maintain a growing multiset of 2D integer points. When queried with a point `(x, y)` (without adding it), count how many ways you can pick 3 stored point occurrences so that the 4 points form a positive-area axis-aligned square.
- **Input → Output:** Stream of `add([x, y])` (returns `None`) and `count([x, y])` (returns an integer count of valid axis-aligned squares formed with `[x, y]` as one corner).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "axis-aligned square of positive area" | Edges are horizontal/vertical (`|dx| == |dy| > 0`), so any two diagonally opposite corners uniquely force the remaining two corners `(a, y)` and `(x, b)`. |
| "Repeated coordinates are allowed and count as distinct stored points" | Store a frequency map `(x, y) → count` and multiply corner counts (`c_diag × c1 × c2`) rather than storing a plain `set`. |
| `0 <= x, y <= 1000` and at most `3000` total calls to `add` and `count` | At most `u ≤ 3000` distinct points exist, so an `O(1)` `add` and `O(u)` `count` does at most `~2.25 × 10⁶` lightweight iterations across all calls—well within limits. |

**What this rules out:**
- **Checking all triples of stored points (`O(n³)` per `count`):** Completely blows up for `n ≈ 1500` (`> 5 × 10⁸` triples per query).
- **2D rotation / general Euclidean square geometry:** Because squares must be axis-aligned (never tilted at 45° or arbitrary angles), we never need vector rotations or distance-matrix checks—only `a != x` and `abs(a - x) == abs(b - y)`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Store all added points in a list `self.points`, and in `count([x, y])` pick each candidate diagonal `(a, b)` from `self.points` and scan `self.points` again to count occurrences of `(a, y)` and `(x, b)`.
- **Counterexample / Bottleneck:**
  - Scanning `self.points` inside the diagonal loop makes each `count` call `O(n²)`. With `1500` `add` calls followed by `1500` `count` calls, worst-case work is `1500 × 1500² ≈ 3.4 × 10⁹` operations → TLE.
  - **Logic trap:** Storing coordinates in a `set` instead of a frequency dictionary fails on Example 1: after adding `[11, 2]` a second time, `count([11, 10])` must return `2`, not `1`. Similarly, forgetting `a != x` allows `(a, b) == (x, y)` to pass `abs(a - x) == abs(b - y)` (`0 == 0`), falsely counting zero-area degenerate squares whenever the query point already exists in the map!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Don't search for three corners independently. Every axis-aligned square anchored at query point `(x, y)` has a **unique** diagonally opposite corner `(a, b)`. Once you pick `(a, b)`, the remaining two corners `(a, y)` and `(x, b)` are forced—zero searching required, just two `O(1)` hash-map lookups!
- **State / Invariant:**
  - `frequencies[(px, py)]` always equals the exact number of times `[px, py]` has been passed to `add`, and never includes query points from `count`.
  - No square is double-counted because iterating over distinct keys `(a, b)` partitions all valid squares by their unique opposite corner relative to `(x, y)`.
  - Because `a != x` and `|a - x| == |b - y|` implies `b != y`, all four corners `(x, y)`, `(a, b)`, `(a, y)`, `(x, b)` are strictly distinct coordinates—so the three stored points can never overlap with one another.
- **Transition / Progression:** For each distinct stored point `(a, b)` with multiplicity `copies`, test the diagonal condition `a != x and abs(a - x) == abs(b - y)`. If it holds, accumulate `copies * freq.get((a, y), 0) * freq.get((x, b), 0)` into `total`.

---

## 6. Visual Dry Run

### Geometry of a Valid Diagonal Pair
```text
(x, y) ------------ (a, y)      Condition: a != x  AND  |a - x| == |b - y|
   |                  |         Forced companions: (a, y) and (x, b)
   |   side = |a-x|   |         Ways = freq[(a,b)] * freq[(a,y)] * freq[(x,b)]
   |                  |
(x, b) ------------ (a, b)
```

### Trace on Example 1
```text
1. add([3, 10]), add([11, 2]), add([3, 2])
   frequencies = {(3, 10): 1, (11, 2): 1, (3, 2): 1}

2. count([11, 10])   (query x = 11, y = 10)
   - (3, 10): |3-11| = 8, |10-10| = 0  --> 8 != 0 (skip)
   - (11, 2): a == x (11 == 11)        --> skip (collinear / zero width)
   - (3,  2): 3 != 11 and |3-11| = 8 == |2-10| = 8  --> VALID DIAGONAL!
              companions: (3, 10) -> 1,  (11, 2) -> 1
              total += 1 * 1 * 1 = 1
   --> returns 1

3. count([14, 8])    (query x = 14, y = 8)
   - (3, 10): |3-14|=11 != |10-8|=2   (skip)
   - (11, 2): |11-14|=3 != |2-8|=6    (skip)
   - (3,  2): |3-14|=11 != |2-8|=6    (skip)
   --> returns 0

4. add([11, 2])
   frequencies = {(3, 10): 1, (11, 2): 2, (3, 2): 1}

5. count([11, 10])   (query x = 11, y = 10)
   - Only (3, 2) passes diagonal check:
     total += freq[(3, 2)] * freq[(3, 10)] * freq[(11, 2)] = 1 * 1 * 2 = 2
   --> returns 2
```

---

## 7. Implementation Blueprint
1. **Initialize (`__init__`):**
   - Create an empty dictionary `self.frequencies = {}` mapping `(x, y)` tuples to integer counts.
2. **Store a point (`add(point)`):**
   - Convert `point` to a 2-tuple `key = tuple(point)` and increment `self.frequencies[key]` (defaulting from `0`).
3. **Count squares (`count(point)`):**
   - Unpack `x, y = point` and set `total = 0`.
   - Iterate over every `(a, b), copies` in `self.frequencies.items()`:
     - Check `a != x` and `abs(a - x) == abs(b - y)`.
     - If true, multiply `copies * self.frequencies.get((a, y), 0) * self.frequencies.get((x, b), 0)` and add to `total`.
4. **Finalize:**
   - Return `total` (never mutate `self.frequencies` during `count`).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `count` called before any `add`: dictionary is empty, loop runs `0` times, returns `0`.
  - Query point `(x, y)` already exists in `self.frequencies` (even multiple times): allowed—its occurrences do **not** interfere because `a != x` skips `(x, y)` as an opposite corner, and `(a, y)` / `(x, b)` cannot equal `(x, y)`.
  - Negative-direction diagonals (e.g., `a < x` or `b < y`, all 4 quadrants around `(x, y)`): handled automatically by `abs(a - x) == abs(b - y)`.
  - High multiplicities: if a square's 3 stored corners each appear `1000` times, `1000³ = 10⁹`, which fits comfortably in Python's arbitrary-precision `int`.
- **Implementation traps:**
  - **Using `defaultdict(int)` and indexing `self.frequencies[(a, y)]` inside the loop:** Accessing a missing companion key inserts `(a, y): 0` into the dictionary while iterating over `.items()`, crashing with `RuntimeError: dictionary changed size during iteration`. Always use `.get(..., 0)` on a plain `dict` (or iterate over a snapshot).
  - **Forgetting `a != x` (zero-area check):** If `(x, y)` itself was added earlier, `abs(x - x) == abs(y - y)` evaluates to `0 == 0` (`True`), adding `freq[(x, y)]³` bogus zero-area squares!
  - **Adding the query point during `count`:** The prompt states counting does **not** store the query point.
  - **Using `[x, y]` directly as a dictionary key:** Lists are unhashable (`TypeError`); convert to `(x, y)` first.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `149. Max Points on a Line` | Not in repo | Another 2D coordinate geometry + hash map problem; anchors one point and groups others by reduced slope instead of checking square diagonals. |
| `1. Two Sum` | `run 1` | Foundational hash-map complement lookup; here, choosing the opposite corner `(a, b)` forces two complement corners `(a, y)` and `(x, b)` in `O(1)`. |
| `454. 4Sum II` | Not in repo | Applies the same frequency-map rule-of-product counting (`count_1 × count_2`) to handle multiplicities without enumerating individual tuples. |
| `380. Insert Delete GetRandom O(1)` | Not in repo | Another stateful data-structure design problem combining `O(1)` updates with hash-map indexing for fast queries. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Given query corner `(x, y)` and candidate opposite corner `(a, b)`, what exact condition guarantees a positive-area axis-aligned square, and what are the coordinates of the two companion corners?
2. Why does iterating over distinct keys `(a, b)` never double-count the same square or reuse the same stored point twice?
3. What runtime bug happens in Python if you back `self.frequencies` with `defaultdict(int)` and read `self.frequencies[(a, y)]` inside `for (a, b), copies in self.frequencies.items():`?

</details>
