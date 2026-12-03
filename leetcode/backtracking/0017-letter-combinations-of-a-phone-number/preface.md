# Preface: 17. Letter Combinations of a Phone Number

> **Topic:** `backtracking` · **Difficulty:** Medium · **Core Pattern:** Fixed-Depth Backtracking (Cartesian Product over Position Choices)

---

## 1. Prerequisites & Core Concepts
### Backtracking (Choose → Explore → Unchoose)
- **What it is:** A depth-first search over a decision tree where you build a partial candidate one step at a time, recurse to complete it, and undo your last choice when returning so sibling branches reuse the same workspace.
- **How it works:** Each recursion level owns one position `index` in `digits`. Because the keypad maps every digit to a fixed set of 3 or 4 letters, the decision tree has a uniform depth equal to `len(digits)` and every root-to-leaf path yields one valid output string.
- **Key operations & costs:**
  - Keypad lookup `keys[digit]`: `O(1)` time, `O(1)` fixed space (8 entries).
  - Append/pop character on mutable `path` buffer: `O(1)` amortized time per step.
  - Materialize completed string via `"".join(path)` at a leaf: `O(n)` time, where `n = len(digits)`.
  - Total across all leaves: `O(n · 4^n)` time, `O(n)` auxiliary space (excluding output).
- **Python toolkit:** This problem uses only Python built-ins (`dict`, `list`, and `str.join`)—no standard-library imports are needed.
  - Store the keypad mapping as a plain `dict[str, str]` (e.g., `"2": "abc"`), because strings are directly iterable character by character.
  - Accumulate characters in a mutable `list[str]` (`path.append(ch)` / `path.pop()`) and call `"".join(path)` only at leaves instead of concatenating immutable strings at every internal node.

---

## 2. Problem Reframing
- **In plain English:** You are given a short string of telephone digits (`'2'`–`'9'`), where each digit corresponds to 3 or 4 letters. Generate every possible string formed by picking exactly one letter for each digit in the same left-to-right order.
- **Input → Output:** A string `digits` of length `1 <= len(digits) <= 4` (defensively handle `""` as well) → a `list[str]` containing all letter combinations in any order (or `[]` if `digits` is empty).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return every resulting string" | Exhaustive enumeration is required—you cannot collapse states with DP or greedy; backtracking fits directly. |
| `1 <= len(digits) <= 4` | Tiny input length signals exponential output size (`<= 4^4 = 256` strings), where `O(n · 4^n)` is instant. |
| "For each digit in `digits`, choose one letter … keeping the digit positions in their original order" | Fixed-depth Cartesian product: level `index` depends only on `digits[index]`, with no global visited tracking or duplicate pruning needed. |

**What this rules out:**
- **Dynamic programming:** We must return every concrete string, not a count or optimal value, and subproblems do not share a single scalar answer to compress.
- **Subset / permutation deduplication:** Digits are processed position-by-position rather than reordered, and each digit's keypad letters are already distinct, so no `used` array or duplicate-skipping guard is required.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Write nested `for` loops (one loop per digit), or pass an immutable string `prefix + letter` down every recursive call / iteratively rebuild a list of prefix strings at every layer.
- **Counterexample / Bottleneck:**
  - Hard-coded nested loops cannot handle variable input lengths (`len(digits)` can be 1, 2, 3, or 4—or `n` in general) without ugly branching.
  - Iterative prefix expansion (`[prefix + letter for prefix in combinations for letter in keys[digit]]`) allocates every intermediate prefix layer in memory (`O(n · 4^n)` peak working space instead of `O(n)` auxiliary space) and performs repeated string copying at every internal level rather than joining once per leaf.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Think of `digits` as `n` slots waiting to be filled from left to right. Slot `index` has an independent menu of 3–4 letters (`keys[digits[index]]`), so DFS simply walks every root-to-leaf path of this `n`-level tree while mutating a single shared `path` buffer.
- **State / Invariant:**
  - `index` is the next digit position to fill (`0 <= index <= len(digits)`).
  - `path` has exact length `index`, and `path[k]` is a valid letter for `digits[k]` for every `0 <= k < index`.
  - When a recursive call returns, `path` is restored to the exact state it had upon entry.
- **Transition / Progression:** Moving from `index` to `index + 1` strictly increases depth toward the base case `index == len(digits)`. Because each level tries every letter in `keys[digits[index]]` in sequence and undoes it via `path.pop()`, every combination is produced once with zero extra state copies along internal edges.

---

## 6. Visual Dry Run
Input: `digits = "23"` (`keys["2"] = "abc"`, `keys["3"] = "def"`).

```text
Level 0 (index=0, digit='2')      Level 1 (index=1, digit='3')      Level 2 (index=2, BASE CASE)
============================      ============================      ============================
path = []
  ├── choose 'a' -> path=['a']
  │     ├── choose 'd' -> path=['a','d']  ──> emit "ad", pop 'd'
  │     ├── choose 'e' -> path=['a','e']  ──> emit "ae", pop 'e'
  │     └── choose 'f' -> path=['a','f']  ──> emit "af", pop 'f'
  │     pop 'a' -> path=[]
  │
  ├── choose 'b' -> path=['b']
  │     ├── choose 'd' -> path=['b','d']  ──> emit "bd", pop 'd'
  │     ├── choose 'e' -> path=['b','e']  ──> emit "be", pop 'e'
  │     └── choose 'f' -> path=['b','f']  ──> emit "bf", pop 'f'
  │     pop 'b' -> path=[]
  │
  └── choose 'c' -> path=['c']
        ├── choose 'd' -> path=['c','d']  ──> emit "cd", pop 'd'
        ├── choose 'e' -> path=['c','e']  ──> emit "ce", pop 'e'
        └── choose 'f' -> path=['c','f']  ──> emit "cf", pop 'f'
        pop 'c' -> path=[]
```

Key decision: at every internal node, `path` is mutated in place (`append` before recursing, `pop` immediately after), so only `O(n)` scratch memory is live at any moment while emitting all `3 × 3 = 9` strings: `["ad","ae","af","bd","be","bf","cd","ce","cf"]`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Guard against an empty `digits` string by returning `[]` immediately.
   - Define the constant digit-to-letters dictionary for `'2'` through `'9'` (remember `'7'` has 4 letters `"pqrs"` and `'9'` has 4 letters `"wxyz"`).
   - Create an empty `result` list and a mutable `path` list of characters.
2. **Main recursion (`backtrack(index)`):**
   - **Base case:** If `index == len(digits)`, join `path` into a string, append it to `result`, and return.
3. **Update / Transition:**
   - Loop over each `letter` in `keys[digits[index]]`:
     - Append `letter` to `path`.
     - Recurse on `index + 1`.
     - Pop the last character from `path` to restore state for the next sibling letter.
4. **Finalize:**
   - Start the search with `backtrack(0)` and return `result`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty input `digits = ""`: Returning `[""]` instead of `[]` is the #1 bug if you skip the early guard, because `backtrack(0)` immediately hits `0 == len("")` and appends `""`.
  - Single digit (e.g., `"2"` or `"9"`): Should return 3 or 4 single-character strings.
  - All 4-letter digits (`"7979"`): Produces `4^4 = 256` strings; ensure `'7'` → `"pqrs"` and `'9'` → `"wxyz"` are mapped accurately.
  - Repeated digits (`"22"`): Valid and allowed—each position independently picks from `"abc"`, yielding 9 combinations including `"aa"`.
- **Implementation traps:**
  - **Keypad typo:** Misplacing `'s'` or `'z'` (giving `'7'` or `'9'` only 3 letters, or shifting `'8'` off `"tuv"`). Double-check all 26 letters are covered once across `'2'`–`'9'`.
  - **Forgetting `path.pop()`:** Leaves prior branch characters stuck in `path`, causing outputs to grow longer than `len(digits)` and corrupting all subsequent branches.
  - **Using a `used` set unnecessarily:** Repeated digits like `"22"` *must* be able to reuse the same letter at different positions; tracking globally used letters would wrongly drop `"aa"`, `"bb"`, `"cc"`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `22. Generate Parentheses` | `run 22` | Also builds fixed-length strings via `path` push/pop backtracking, but branches are constrained by open/close parenthesis counts rather than a lookup table. |
| `77. Combinations` | Not in repo | Also uses fixed-depth backtracking, but enforces a monotonic `start` index so choices are unordered subsets instead of ordered per-position Cartesian products. |
| `78. Subsets` | `run 78` | Shares the same choose/explore/unchoose skeleton, except every node (not just full-depth leaves) is recorded as a valid subset. |
| `93. Restore IP Addresses` | Not in repo | Fixed 4-segment backtracking over a digit string, adding variable-width slicing (1–3 digits) and numeric range validation (`0..255`). |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must you check `if not digits: return []` before calling `backtrack(0)`? What would the recursion return without it?
2. Why is mutating a shared `path` list (`append`/`pop`) and joining at leaves preferred over passing `prefix + letter` or expanding prefix lists iteratively?
3. What are the tight time and auxiliary space complexities in terms of `n = len(digits)`, and why does the base of the exponent equal 4 instead of 3?

</details>
