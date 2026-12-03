# Preface: 678. Valid Parenthesis String

> **Topic:** `greedy` · **Difficulty:** Medium · **Core Pattern:** Greedy Balance-Range Tracking (`[low, high]`)

---

## 1. Prerequisites & Core Concepts
### Parenthesis Balance Invariant & Feasible Interval Tracking
- **What it is:** A generalization of the classic single-integer parenthesis balance counter (`open_count`) to a contiguous range `[low, high]` representing the minimum and maximum possible number of unmatched `'('` characters after scanning a prefix.
- **How it works:** Without wildcards, a string of `'('` and `')'` is valid if and only if the running balance `open_count` never dips below `0` and ends at `0`. With `'*'`, each wildcard can shift the balance by `-1`, `0`, or `+1`. Because those three choices are consecutive integers, the set of *all* reachable valid balances after any prefix is always a **contiguous integer interval** `[low, high]` — no gaps ever form, so tracking just its two endpoints captures every possible assignment of `'*'` simultaneously!
- **Key operations & costs:**
  - Single left-to-right pass over `s`: `O(n)` time.
  - Update two integers (`low`, `high`) per character: `O(1)` time per step, `O(1)` total space.
- **Python toolkit:**
  The optimal greedy solution uses only Python built-ins (`int`, `max`, string iteration) — no standard-library imports are needed.
  - `low = high = 0` initializes both bounds of the feasible unmatched-open interval in `O(1)` space.
  - `low = max(0, low)` prunes negative (invalid) prefix paths while keeping every non-negative reachable balance intact.
  - *(Note: If you explore the `O(n^2)` top-down DP alternative first, Python's `functools.lru_cache` memoizes `(index, open_count)` states, though greedy range tracking beats it in both time and space.)*

---

## 2. Problem Reframing
- **In plain English:** Given a string containing `'('`, `')'`, and wildcards `'*'`, where each `'*'` can independently become `'('`, `')'`, or an empty string `""`, decide whether at least one assignment of the wildcards produces a properly matched parenthesis string.
- **Input → Output:** `s: str` containing only `'('`, `')'`, `'*'` (`1 <= len(s) <= 100`) → `bool`, `True` if some valid interpretation exists, `False` otherwise.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| Valid parentheses (`(` matched to later `)`) | Prefix balance must stay `>= 0` everywhere and reach `0` at the end |
| `'*'` branches 3 ways: `-1`, `0`, or `+1` to balance | Reachable balances stay contiguous (`[low, high]`), collapsing exponential/DP branching into two bounds |
| `1 <= s.length <= 100` | `O(3^n)` backtracking still TLEs (`3^100`), while `O(n^2)` DP passes and `O(n)` / `O(1)` greedy is optimal |
| Return boolean ("whether *some* choices work") | We only need existence (`0 in [low, high]` at the end), not reconstructing the actual string |

**What this rules out:**
- **Pure DFS / Backtracking (`O(3^n)`):** Even at `n = 100`, strings of all `'*'` blow up exponentially without memoization or range compression.
- **Global character counting (ignoring order):** Counts alone cannot detect order violations like `")("` or `"*("` where a closing character or star appears *before* the `'('` it needs to close.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. *Commit each `'*'` greedily on the spot:* E.g., turn `'*'` into `')'` whenever `open > 0`, or always treat `'*'` as `""` unless forced.
  2. *Compare total counts:* Check `abs(count('(') - count(')')) <= count('*')`.
- **Counterexample / Bottleneck:**
  - **Eagerly committing `'*'` as `')'` fails** on `s = "(*))"`:
    - After `'('`, `open = 1`. Greedily turning `'*'` into `')'` drops `open` to `0`, so the very next `')'` crashes to `open = -1` (false negative), even though choosing `'*' -> '('` yields `"(())"`, which is valid!
  - **Eagerly committing `'*'` as `'('` fails** on `s = "((*)"`: leaves `open = 2` unmatched at the end, even though `'*' -> ')'` gives `"(())"`.
  - **Global count check fails** on `s = "*("`: `abs(1 - 0) <= 1` passes the count check, yet `'*'` occurs *before* `'('` and cannot close it -> must return `False`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Don't commit to a single choice for `'*'` — keep *all* valid choices alive at once as an interval `[low, high]`.
  - `low`: the **minimum** possible number of unmatched `'('` (treating `'*'` as `')'` whenever it wouldn't drop below `0`).
  - `high`: the **maximum** possible number of unmatched `'('` (treating every `'*'` as `'('`).
  Because every character shifts the entire reachable set by `+1`, `-1`, or `{-1, 0, +1}`, the set of valid open counts after every prefix stays a single gap-free integer range `[low, high]`!
- **State / Invariant:** After processing prefix `s[:i]`, if we have not returned `False`, then **every** integer `c` with `low <= c <= high` is an achievable unmatched-`'('` count via some valid prefix assignment of wildcards (and no integer outside `[low, high]` is achievable).
- **Transition / Progression:**
  - `'('` -> `low += 1`, `high += 1` (mandatory open).
  - `')'` -> `low -= 1`, `high -= 1` (mandatory close).
  - `'*'` -> `low -= 1`, `high += 1` (could close, stay empty, or open).
  - **Early failure check:** If `high < 0`, even turning *every* `'*'` into `'('` left too many `')'` -> no valid assignment can ever recover, return `False` immediately.
  - **Clamp `low = max(0, low)`:** Why is clamping valid? Any path that dipped to `-1` is illegal and must be discarded; meanwhile, if `low` became `-1` while `high >= 0`, then `0` is guaranteed to lie inside `[-1, high]`, so `0` is genuinely achievable via a valid prefix (e.g., treating an earlier `'*'` as `""` instead of `')'`).
  - At the end of `s`, a valid balanced string exists iff `0` is in `[low, high]` — and since `low >= 0` always, that simplifies to `low == 0`.

---

## 6. Visual Dry Run
Trace on Example 3: `s = "(*))"`

```text
Start: low = 0, high = 0   (reachable valid open counts: {0})

idx | char | raw [low, high] | high < 0? | clamp low=max(0,low) | Reachable open counts
----+------+-----------------+-----------+----------------------+----------------------
 0  | '('  |    [1, 1]       |    No     |       [1, 1]         | {1}
 1  | '*'  |    [0, 2]       |    No     |       [0, 2]         | {0, 1, 2}
 2  | ')'  |   [-1, 1]       |    No     |       [0, 1]         | {0, 1}   <-- KEY: discard -1 branch!
 3  | ')'  |   [-1, 0]       |    No     |       [0, 0]         | {0}

End of string: low == 0 -> return True  (corresponds to "(())")
```

Contrast with `s = "*("`:
- `i = 0 ('*')`: raw `[-1, 1]` -> clamped `[0, 1]`
- `i = 1 ('(')`: raw `[1, 2]` -> `[1, 2]`
- End: `low = 1 != 0` -> return `False` (the `'('` can never be closed by an earlier `'*'`).

---

## 7. Implementation Blueprint
1. **Initialize:** Set `low = 0` and `high = 0`.
2. **Scan left to right:** Iterate through each character `char` in `s`:
   - If `char == '('`, increment both `low` and `high`.
   - Else if `char == ')'`, decrement both `low` and `high`.
   - Else (`char == '*'`), decrement `low` and increment `high`.
3. **Validate & clamp:**
   - If `high < 0`, return `False` immediately (unrecoverable surplus of `')'`).
   - Clamp `low = max(0, low)` to drop invalid negative balance branches.
4. **Finalize:** Return `low == 0`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single character: `"("` -> `[1, 1]` (`False`), `")"` -> `high = -1` (`False`), `"*"` -> `[0, 1]` (`True`, acts as empty).
  - Leading `')'` (`")*"`): Immediately triggers `high = -1 < 0` on index `0` and returns `False`.
  - Trailing `'('` (`"*("`): Ends with `low = 1 > 0` and returns `False`.
  - All wildcards (`"***"`): `[low, high]` grows to `[0, 3]`, ends with `low == 0` -> `True`.
- **Implementation traps:**
  - **Checking `high < 0` only at the end:** Fails on `")("`! On `")("`, index `0` makes `high = -1`, then index `1` brings `high` back to `0` — you *must* return `False` as soon as `high < 0` mid-string.
  - **Forgetting to clamp `low = max(0, low)`:** Fails on `"*("`! Without clamping, `'*'` sets `low = -1`, and the trailing `'('` brings `low` back up to `0`, falsely returning `True`.
  - **Checking `low <= 0 <= high` without clamping:** Suffers the exact same bug on `"*("` because an illegal negative balance got cancelled out by a later `'('`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `20. Valid Parentheses` | `run 20` | The foundational version without `'*'` wildcards, where a single exact balance (or stack for multiple bracket types) suffices instead of an interval. |
| `32. Longest Valid Parentheses` | Not in repo | Extends validity checking to finding the longest valid substring using a stack or two-pass balance counters. |
| `55. Jump Game` | `run 55` | Same greedy range-compression idea: tracking a reachable bound collapses DP/branching into `O(n)` time and `O(1)` space. |
| `44. Wildcard Matching` | Not in repo | Another `'*'` wildcard problem where matching two strings generally uses 2D DP, contrasting with `678`'s scalar balance interval. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is the set of valid unmatched `'('` counts after any prefix guaranteed to be a contiguous integer interval `[low, high]` with no gaps?
2. What exact two bugs happen if you (a) forget to check `high < 0` inside the loop, or (b) forget to clamp `low = max(0, low)` inside the loop? Give a 2-character counterexample for each.
3. At the end of the string, why is checking `low == 0` sufficient without also checking `high >= 0`?

</details>
