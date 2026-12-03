# Preface: 846. Hand of Straights

> **Topic:** `greedy` · **Difficulty:** Medium · **Core Pattern:** Sorted Frequency Greedy

---

## 1. Prerequisites & Core Concepts

### Frequency Map (`Counter`)
- **What it is:** A hash table mapping each distinct card value to the number of unused copies currently remaining in the hand.
- **How it works:** Instead of deleting elements from a list (which costs `O(n)` per removal), decrementing counts in a hash map consumes cards in `O(1)` time while cleanly handling duplicates.
- **Key operations & costs:**
  - Build frequency map from `n` cards: `O(n)` time, `O(n)` space.
  - Check availability or decrement a card value: `O(1)` average time.
- **Python toolkit:**
```python
from collections import Counter
```
  - `Counter(hand)` counts all card occurrences in a single pass.
  - Missing keys return `0` automatically (`remaining[needed] == 0` never raises `KeyError`), which simplifies checking whether the next consecutive value exists.
  - Decrementing with `remaining[needed] -= 1` is safe as long as you check `remaining[needed] == 0` first so counts never go negative.

### Sorting + Greedy Forcing
- **What it is:** Ordering cards ascending so the smallest remaining unused card is always discovered first.
- **How it works:** Because every group consists of consecutive integers `[x, x + 1, ..., x + groupSize - 1]`, the smallest card currently left in the hand cannot be in the middle or end of any group — it is *forced* to be the start of a group.
- **Key operations & costs:**
  - `sorted(hand)` (or `sorted(remaining)`): `O(n log n)` time, `O(n)` space.
  - Total decrements across all formed groups: at most `n` (`O(n)` total work across the inner loop).

---

## 2. Problem Reframing
- **In plain English:** Determine whether a multiset of integer cards can be completely partitioned into groups of size `groupSize`, where each group is a run of `groupSize` strictly consecutive integers (e.g., `x, x+1, ..., x+groupSize-1`). Duplicate card values are distinct physical cards and must belong to different groups.
- **Input → Output:** Given an integer list `hand` (`1 <= len(hand) <= 10^4`, `0 <= hand[i] <= 10^9`) and an integer `groupSize` (`1 <= groupSize <= len(hand)`), return `True` if every card can be placed into a valid group with none left over, or `False` otherwise.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "every group must contain `groupSize` consecutive integers" | Group membership is rigidly constrained; the smallest remaining value has only one possible role (group start). |
| "every card must be used exactly once" | Immediate divisibility check: `len(hand) % groupSize == 0` is necessary. |
| `1 <= hand.length <= 10^4` | `O(n log n)` sorting + linear consumption easily passes; `O(n^2)` repeated scanning risks TLE on worst-case inputs. |
| `0 <= hand[i] <= 10^9` | Card values are huge and sparse → must use a hash map (`Counter`), never a direct-indexed array of size `max(hand)`. |

**What this rules out:**
- **Backtracking / Exact Cover:** Trying all possible groupings is exponential; because the smallest remaining card's group is uniquely forced, there is zero branching.
- **Bucket / Counting Sort over value range:** `hand[i]` can reach `10^9`, so allocating an array indexed by card value would blow up memory.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (unsorted / arbitrary-start greedy):** Scan `hand` in its given order and greedily build a consecutive run starting from whichever unused card you see first.
- **Counterexample:** `hand = [2, 3, 1, 4]`, `groupSize = 2`
  - Starting at the first element `2` forms `[2, 3]`, leaving `{1, 4}`, which cannot form a consecutive pair — falsely returning `False`!
  - Starting from the smallest available card `1` forms `[1, 2]`, leaving `[3, 4]` → `True`.
- **Second instinct (sorted array with `used` flags and linear forward scan):** Sort `hand`, pick the first unused card, and scan forward through the sorted list to find `start + 1`, `start + 2`, etc.
- **Bottleneck:** When there are many duplicate values (e.g., thousands of copies of `1, 2, 3`), each group scans past thousands of already-used or duplicate entries, degrading to `O(n^2)` time. Using a `Counter` jumps straight to `needed` in `O(1)` time.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** At any point, let `v` be the smallest card value still having `remaining[v] > 0`. No card `v - 1` exists anymore, so `v` **cannot** extend any group started earlier. Therefore, every remaining copy of `v` *must* start a group `[v, v + 1, ..., v + groupSize - 1]`.
- **State / Invariant:**
  - `remaining[x]`: Exact count of cards with value `x` not yet assigned to any group.
  - When iterating `value` in ascending sorted order, every card strictly smaller than `value` already has `remaining == 0`.
- **Transition / Progression:**
  - If `remaining[value] == 0`, all copies of `value` were already consumed by groups started at earlier values, so skip it.
  - Otherwise, attempt to consume one copy each of `value, value + 1, ..., value + groupSize - 1`. If any `needed` value has `remaining[needed] == 0`, no valid completion exists — return `False` immediately.
  - Because each card is decremented at most once across the entire run, the inner loop performs at most `n` total decrements (`O(n)` amortized).
  - *(Note: You can even avoid sorting for `O(n)` time by walking backward from any unused card via `start - 1` in `Counter` to locate the bottom of its consecutive run before consuming upward.)*

---

## 6. Visual Dry Run
Input: `hand = [1, 2, 3, 6, 2, 3, 4, 7, 8]`, `groupSize = 3`

1. Divisibility check: `len(hand) = 9`, `9 % 3 == 0` (proceed).
2. `remaining = {1:1, 2:2, 3:2, 4:1, 6:1, 7:1, 8:1}`
3. `sorted(hand) = [1, 2, 2, 3, 3, 4, 6, 7, 8]`

```text
Iter  value  rem[value]  Action                       remaining (non-zero counts)
----  -----  ----------  ---------------------------  ---------------------------------
  1     1        1       Form [1, 2, 3]               {2:1, 3:1, 4:1, 6:1, 7:1, 8:1}
  2     2        1       Form [2, 3, 4]               {6:1, 7:1, 8:1}
  3     2        0       Skip (already consumed)      {6:1, 7:1, 8:1}
  4     3        0       Skip (already consumed)      {6:1, 7:1, 8:1}
  5     3        0       Skip (already consumed)      {6:1, 7:1, 8:1}
  6     4        0       Skip (already consumed)      {6:1, 7:1, 8:1}
  7     6        1       Form [6, 7, 8]               {}
  8     7        0       Skip (already consumed)      {}
  9     8        0       Skip (already consumed)      {}
```

All cards consumed cleanly → return `True`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Check if `len(hand) % groupSize != 0`; if so, return `False` immediately.
   - Build a frequency map `remaining` from `hand` using `Counter`.
2. **Main loop:**
   - Iterate `value` through `sorted(hand)` (ascending order).
   - If `remaining[value] == 0`, continue to the next card.
3. **Update / Transition:**
   - Loop `needed` from `value` to `value + groupSize - 1` (inclusive):
     - If `remaining[needed] == 0`, return `False` immediately (cannot complete the forced straight).
     - Decrement `remaining[needed]` by `1`.
4. **Finalize:**
   - If the outer loop completes without failing, every card has been placed into a valid straight; return `True`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `groupSize == 1`: Always returns `True` (every card is its own 1-card straight; `len(hand) % 1 == 0`).
  - `len(hand) % groupSize != 0`: Must return `False` up front (e.g., `[1, 2, 3, 4, 5]` with `groupSize = 4`).
  - Duplicate cards exceeding downstream supply: e.g., `hand = [1, 1, 2, 3]`, `groupSize = 2` → first `1` consumes `[1, 2]`, second `1` needs another `2` which is now `0` → returns `False`.
  - Card value `0` or `10^9`: `0` is a valid card value (never treat `value == 0` as falsy); large values like `10^9` work seamlessly in `Counter`.
- **Implementation traps:**
  - **Iterating over `sorted(remaining)` (unique keys) vs `sorted(hand)`:** If you iterate over unique keys `sorted(remaining)` instead of `sorted(hand)`, a key with `count = remaining[value] > 1` must start `count` groups (decrementing each `needed` by `count`, failing if `remaining[needed] < count`). If you iterate over `sorted(hand)` directly, each duplicate appears `count` times, so decrementing by `1` per visit handles duplicates automatically.
  - **Negative counts:** Always check `remaining[needed] == 0` *before* decrementing, otherwise `Counter` silently stores `-1` and causes false positives later.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `128. Longest Consecutive Sequence` | `run 128` | Also uses a hash lookup to find the smallest element of each consecutive integer run (`x - 1` absent), which inspires the `O(n)` bonus optimization here. |
| `621. Task Scheduler` | `run 621` | Another frequency-based greedy grouping problem with fixed block size, but maximizes idle-aware scheduling rather than consecutive integer runs. |
| `767. Reorganize String` | Not in repo | Greedily consumes character frequencies to satisfy an adjacency constraint; here the constraint is consecutive value order rather than highest frequency. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is the smallest remaining unused card *always* forced to be the start of a consecutive group?
2. Why is the nested loop (`for value in sorted(hand): for needed in range(...)`) `O(n log n)` overall rather than `O(n * groupSize)`?
3. What subtle bug happens if you iterate over `sorted(remaining.keys())` and decrement by `1` instead of by `remaining[value]`?

</details>
