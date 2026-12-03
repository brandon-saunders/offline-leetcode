# Preface: 125. Valid Palindrome

> **Topic:** `two-pointers` · **Difficulty:** Easy · **Core Pattern:** Converging Two Pointers (In-Place Filtering)

---

## 1. Prerequisites & Core Concepts
### Converging Two Pointers on Strings
- **What it is:** A linear scan using two opposite-end indices (`left` starting at `0`, `right` starting at `n - 1`) that march inward toward the center to verify symmetric relationships without extra buffers.
- **How it works:** A string is a palindrome if and only if every valid character at distance `k` from the front matches the valid character at distance `k` from the back. By skipping ignored characters on the fly whenever either pointer lands on punctuation or whitespace, you simulate scanning a cleaned string while allocating zero extra memory.
- **Key operations & costs:**
  - String indexing `s[i]`: `O(1)`
  - Character classification `ch.isalnum()` & case folding `ch.lower()`: `O(1)` per single ASCII character
  - Full inward sweep: `O(n)` time, `O(1)` auxiliary space
- **Python toolkit:** No standard-library imports are required — built-in `str` methods handle classification and normalization directly.
  - `ch.isalnum()` returns `True` for letters (`a–z`, `A–Z`) and digits (`0–9`), and `False` for spaces and punctuation. (Don't use `isalpha()` — digits must be kept!)
  - `ch.lower()` normalizes uppercase ASCII letters to lowercase in `O(1)` without mutating the immutable string `s`.

---

## 2. Problem Reframing
- **In plain English:** Strip away all non-alphanumeric characters conceptually and treat uppercase and lowercase letters as identical; decide whether the remaining characters read the same forward and backward.
- **Input → Output:** `s: str` (printable ASCII, length `1` to `2 * 10^5`) → `bool` (`True` if the filtered lowercase sequence is a palindrome, `False` otherwise). If no alphanumeric characters remain (e.g., `" "` or `"!!!"`), return `True`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| **"reads identically forward and backward"** | Classic symmetry check between mirrored positions → converging `left` and `right` pointers |
| **"Ignore every character that is not a letter or a digit"** | Conditional pointer skipping lets you filter lazily in `O(1)` space instead of building a new string |
| `1 <= len(s) <= 2 * 10^5` | Demands `O(n)` time; avoiding `O(n)` string copies keeps memory strictly `O(1)` |
| **"without regard to case"** | Normalize both characters with `.lower()` right at the comparison step |

**What this rules out:**
- **Expand-around-center (`O(n^2)`):** Needed when *searching* for palindromic substrings inside a larger string, not when validating the whole string at once.
- **Stack / deque buffering:** Pushing half the string onto a stack uses `O(n)` space and still requires knowing the filtered midpoint up front, which isn't known when noise characters are unevenly distributed.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two common pitfalls appear here:
  1. **Filter-and-reverse (`O(n)` space):** Building `filtered = "".join(...)` and checking `filtered == filtered[::-1]` allocates two extra strings of length up to `2 * 10^5`, missing the optimal `O(1)` space solution.
  2. **Unbounded inner skip loops:** Writing `while not s[left].isalnum(): left += 1` inside the main loop without guarding `left < right`.
- **Counterexample / Bottleneck:** On Example 3 (`s = " "`, or `s = ".,"`):
  - An unguarded `while not s[left].isalnum(): left += 1` increments `left` past `len(s) - 1` and crashes with `IndexError: string index out of range`.
  - Using `if / elif` inside a single `while left < right` loop (as in the optimal solution) eliminates nested loop bounds entirely!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You don't need to align raw indices symmetrically (e.g., `i` and `n - 1 - i`) because noise characters can appear unevenly on either side. Instead, align the **next valid alphanumeric character** from the left with the **next valid alphanumeric character** from the right—independently advancing whichever pointer is currently stuck on noise.
- **State / Invariant:** At the start of every iteration of `while left < right`:
  - Every alphanumeric character in `s[0 : left]` has already been matched with its mirrored alphanumeric counterpart in `s[right + 1 : n]`.
  - The remaining unchecked substring is strictly `s[left : right + 1]`.
- **Transition / Progression:**
  - If `s[left]` is not alphanumeric → `left += 1` (discard left noise).
  - Else if `s[right]` is not alphanumeric → `right -= 1` (discard right noise).
  - Else both are alphanumeric:
    - If `s[left].lower() != s[right].lower()` → mismatch found; return `False` immediately.
    - Otherwise → match confirmed; advance `left += 1` and `right -= 1`.
  - Every branch strictly shrinks `right - left` by `1` or `2`, so each index is visited at most once. When `left >= right`, at most one unchecked character remains (a middle character always equals itself), so the invariant guarantees the string is a palindrome.

---

## 6. Visual Dry Run
Tracing Example 2: `s = "race a car"` (`n = 10`).

```text
Index:  0   1   2   3   4   5   6   7   8   9
Char:  'r' 'a' 'c' 'e' ' ' 'a' ' ' 'c' 'a' 'r'

Step 1: left=0 ('r'), right=9 ('r') -> both alnum, 'r' == 'r'  => left=1, right=8
Step 2: left=1 ('a'), right=8 ('a') -> both alnum, 'a' == 'a'  => left=2, right=7
Step 3: left=2 ('c'), right=7 ('c') -> both alnum, 'c' == 'c'  => left=3, right=6
Step 4: left=3 ('e'), right=6 (' ') -> s[6] not alnum (skip!)  => left=3, right=5
Step 5: left=3 ('e'), right=5 ('a') -> both alnum, 'e' != 'a'  => return False
```

*(On Example 1 `"A man, a plan, a canal: Panama"`, the same logic skips spaces, commas, and colons on either side, normalizes `'A'.lower() == 'a'` and `'P'.lower() == 'p'`, and converges to `left == right` at `'c'`, returning `True`.)*

---

## 7. Implementation Blueprint
1. **Initialize:** Place `left = 0` and `right = len(s) - 1`.
2. **Main loop:** Continue while `left < right`.
3. **Update / Transition:** Handle one decision per iteration with an `if / elif / else` chain:
   - If `s[left]` is not alphanumeric, increment `left`.
   - Else if `s[right]` is not alphanumeric, decrement `right`.
   - Else if the lowercase versions of `s[left]` and `s[right]` differ, return `False` immediately.
   - Else (they match), increment `left` and decrement `right`.
4. **Finalize:** If the loop exits without returning `False`, all mirrored alphanumeric pairs matched; return `True`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Only non-alphanumeric characters (`" "`, `".,!?"`): pointers cross without ever comparing characters, returning `True` (empty filtered sequence is a palindrome).
  - Single character (`"a"`, `"?"`): `left == right` immediately skips the loop and returns `True`.
  - Digits mixed with letters (`"0P"`): `'0'` is alphanumeric (`'0'.isalnum() == True`), so `"0P"` must return `False`—not `True`!
- **Implementation traps:**
  - **Using `.isalpha()` instead of `.isalnum()`:** Wrongly drops digits (`"0P"` would falsely return `True`).
  - **Checking `abs(ord(a) - ord(b)) == 32` for case-insensitivity:** Broken for digits and punctuation! For example, `ord('0') = 48` and `ord('P') = 80` differ by `32`, falsely equating `'0'` with `'P'`. Always use `.lower()`.
  - **Forgetting `left < right` inside inner skip loops:** If you use inner `while` loops instead of a single `if / elif` branch, always guard them with `left < right`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `167. Two Sum II - Input Array Is Sorted` | `run 167` | Shares the exact `left = 0, right = n - 1`, `while left < right` converging-pointer template, but narrows based on sum comparison rather than symmetry. |
| `5. Longest Palindromic Substring` | `run 5` | Tests palindromes by expanding two pointers *outward* from every possible center rather than converging inward from the string ends. |
| `647. Palindromic Substrings` | `run 647` | Counts all palindromic substrings using outward two-pointer expansion (or DP) instead of checking a single whole-string palindrome. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `"0P"` a famous bug-catching test case for `125. Valid Palindrome`?
2. How does writing an `if / elif / else` chain inside `while left < right` avoid out-of-bounds bugs on an all-punctuation string like `",,,"`?
3. What invariant holds for `s[0 : left]` and `s[right + 1 : n]` at the start of every iteration?

</details>
