# Preface: 217. Contains Duplicate

> **Topic:** `arrays-and-hashing` · **Difficulty:** Easy · **Core Pattern:** Hash Set Membership Lookup

---

## 1. Prerequisites & Core Concepts

### Hash Set (Constant-Time Membership)
- **What it is:** An unordered collection of unique hashable elements backed by a hash table. Think of it as a checklist where you can ask "Have I seen this exact number before?" in constant average time regardless of how many items are already recorded.
- **How it works:** Inserting or looking up a value computes its hash code to jump straight to its bucket instead of scanning previously seen values one by one. This trades O(n) extra memory to eliminate the inner linear scan of brute force.
- **Key operations & costs:**
  - Membership test (`value in seen`): O(1) average time (O(n) worst-case under pathological hash collisions)
  - Insertion (`seen.add(value)`): O(1) average time
  - Length query (`len(seen)`): O(1) time
- **Python toolkit:**
  - Uses Python built-ins only (`set`).
  - `seen = set()` creates an empty hash set (note: `{}` creates an empty `dict`, not a `set`).
  - Prefer incremental `for value in nums:` with early return over `len(set(nums)) < len(nums)`: both are O(n) worst-case, but the explicit loop exits immediately on the first duplicate instead of hashing the entire array.

---

## 2. Problem Reframing
- **In plain English:** Given a list of integers, decide whether any integer appears at least twice.
- **Input → Output:** Given `nums: list[int]` (`1 <= len(nums) <= 10^5`), return `True` if there exist two distinct indices `i != j` with `nums[i] == nums[j]`, and `False` if all elements are unique.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "at least one value occurs more than once" | Pure existence / membership check — you don't need indices, frequencies, or sorted order. |
| `1 <= len(nums) <= 10^5` | Pairwise O(n²) comparison (~5 × 10⁹ pairs) will TLE; target O(n) with a hash set (or O(n log n) via sorting). |
| `-10^9 <= nums[i] <= 10^9` | Value range spans `2 × 10^9` integers (including negatives), ruling out a direct-indexed boolean array. |

**What this rules out:**
- **Direct-indexed counting/visited array:** Allocating an array indexed by `nums[i]` would require ~`2 × 10^9` slots and immediately blow memory limits.
- **In-place sign-flipping / index marking** (like `442. Find All Duplicates in an Array`): Only works when values are constrained to `[1, n]`; here values can be negative or up to `10^9`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Nested loops):** For each index `i`, scan every later index `j > i` to check whether `nums[i] == nums[j]`.
  - **Bottleneck:** On an all-distinct array of length `n = 10^5` (worst case, since no early exit triggers), this performs `n(n - 1) / 2 ≈ 5 × 10^9` comparisons → TLE.
- **Hidden Python trap (Using a `list` as `seen`):** Writing `seen = []` and checking `if value in seen:` *looks* like a single loop, but `in` on a Python `list` performs an O(n) linear scan!
  - **Counterexample / Bottleneck:** On `nums = [0, 1, 2, ..., 99999]`, `value in seen` scans `0, 1, 2, ..., n - 1` elements across iterations, silently degrading runtime back to O(n²).
- **Sorting trade-off:** Sorting (`O(n log n)`) makes duplicates adjacent and uses less space if done in place, but pays an unnecessary `log n` factor when O(n) hash lookup is available.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Instead of searching *ahead* for a twin of `nums[i]` (which costs O(n) per element), remember everything seen *behind* you in a hash set so checking for a twin costs O(1).
- **State / Invariant:** Before inspecting `nums[i]`:
  - `seen` contains the exact set of values in `nums[0..i - 1]`.
  - All values in `nums[0..i - 1]` are mutually distinct (otherwise the loop would already have returned `True`).
- **Transition / Progression:** Scan `nums` from left to right. If the current `value` is already in `seen`, we have found a second occurrence and immediately return `True`. Otherwise insert `value` into `seen` to preserve the invariant for index `i + 1`. Reaching the end of the array proves every element was unique → return `False`.

---

## 6. Visual Dry Run
Trace on Example 1: `nums = [1, 2, 3, 1]`

```text
Step | Index | value | value in seen? | Action                 | seen after step
-----+-------+-------+----------------+------------------------+-----------------
  1  |   0   |   1   | No             | seen.add(1)            | {1}
  2  |   1   |   2   | No             | seen.add(2)            | {1, 2}
  3  |   2   |   3   | No             | seen.add(3)            | {1, 2, 3}
  4  |   3   |   1   | YES!           | return True (early!)   | {1, 2, 3}
```

Contrast with Example 2: `nums = [1, 2, 3, 4]`
- Steps 1–4 insert `1`, `2`, `3`, `4` into `seen` with no hit.
- Loop finishes → returns `False`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty hash set `seen`.
2. **Main loop:** Iterate through each `value` in `nums`.
3. **Update / Transition:** Check whether `value` is already in `seen`. If so, return `True` immediately. Otherwise, add `value` to `seen`.
4. **Finalize:** If the loop completes without returning, no duplicates exist — return `False`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-element array (`nums = [42]`): Cannot contain a duplicate; inserts `42`, finishes loop, returns `False`.
  - Negative and extreme values (`[-10^9, 0, 10^9, -10^9]`): Python's `set` hashes negative and large integers cleanly without range assumptions.
  - Duplicate at the very start (`[5, 5, 1, 2, ..., 99999]`): Early-exit loop finishes in O(1) (2 iterations) rather than scanning all `10^5` items.
- **Implementation traps:**
  - **Using `seen = {}` instead of `set()`:** `{}` creates a `dict`, which has no `.add()` method and raises `AttributeError`.
  - **Using a `list` for `seen`:** Silently turns O(1) lookups into O(n) scans, causing O(n²) TLE.
  - **Using a `dict` of counts unnecessarily:** Counting frequencies works, but a `set` is simpler, cleaner, and uses less memory because you never need counts beyond `1`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1. Two Sum` | `run 1` | Upgrades the `seen` hash set to a hash map storing each value's index so you can look up `target - value` in O(1). |
| `442. Find All Duplicates in an Array` | Not in repo | Finds all duplicates in O(1) extra space by exploiting a tight `[1, n]` value constraint that `217` does not have. |
| `287. Find the Duplicate Number` | `run 287` | Restricts values to `[1, n]` and forbids extra space or mutation, replacing the hash set with Floyd's cycle detection. |
| `128. Longest Consecutive Sequence` | `run 128` | Uses a hash set for O(1) membership checks to find sequence starts and extend runs in O(n) total time. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `value in seen` O(1) average for a `set`, and what goes wrong if `seen` is a `list`?
2. What is the time/space trade-off between the hash-set approach and the sorting approach?
3. When does the explicit loop with early return outperform the one-liner `len(set(nums)) < len(nums)`?

</details>
