# Preface: 202. Happy Number

> **Topic:** `math-and-geometry` · **Difficulty:** Easy · **Core Pattern:** Floyd's Cycle Detection (Fast & Slow Pointers)

---

## 1. Prerequisites & Core Concepts

### Implicit Functional Graph & Digit Extraction
- **What it is:** A directed graph where every integer `v` has exactly one outgoing edge to `step(v)`, the sum of the squares of its base-10 digits. You never store nodes or edges explicitly—you compute the next node on the fly.
- **How it works:** Repeatedly dividing `v` by `10` peels off its least-significant decimal digit (`v % 10`) and shifts the remaining digits right (`v // 10`) until `v` becomes `0`.
- **Key operations & costs:**
  - Single digit extraction via `divmod(v, 10)`: `O(1)`
  - Full `step(v)` transition across all decimal digits of `v`: `O(log₁₀ v)`
- **Python toolkit:** No standard-library imports are needed—only Python built-ins:
  - `divmod(value, 10)` returns `(value // 10, value % 10)` in one call, cleanly extracting the last digit while shrinking `value`.
  - `set` (built-in hash set) offers `O(1)` average membership checks if you implement the simpler `O(log n)`-space visited-set baseline before optimizing to `O(1)` space.

### Floyd's Cycle Detection (Tortoise and Hare)
- **What it is:** A two-pointer algorithm for detecting whether a deterministic sequence `x → f(x) → f(f(x)) → ...` enters a cycle, using `O(1)` extra memory.
- **How it works:** Maintain two pointers: `slow` advances 1 step per iteration (`f(slow)`) and `fast` advances 2 steps per iteration (`f(f(fast))`). If the sequence terminates at a target (`1`), `fast` reaches it first. If the sequence loops forever in a cycle of length `L`, once both pointers enter the cycle, the gap between `fast` and `slow` closes by `1` each iteration, guaranteeing a collision within at most `L` steps.
- **Key operations & costs:**
  - Advance `slow` (`1` step) and `fast` (`2` steps): `O(log v)` per transition (`O(1)` once values shrink to ≤ 3 digits)
  - Auxiliary space: `O(1)` (only two integers)

---

## 2. Problem Reframing
- **In plain English:** Start at a positive integer `n` and repeatedly replace it with the sum of the squares of its decimal digits. Determine whether this chain eventually hits `1`, or instead traps itself in a repeating loop that never hits `1`.
- **Input → Output:** A positive integer `n` (`1 ≤ n ≤ 2³¹ - 1`) → a boolean (`True` if the sequence reaches `1`, `False` if it cycles without reaching `1`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "repeatedly replace the number by ... reaches `1` ... or enters a cycle" | Deterministic `x → f(x)` transition forming a functional graph (each state has out-degree `1`); cycle detection applies directly. |
| `1 <= n <= 2**31 - 1` (at most 10 decimal digits) | Even the worst 10-digit input (`1,999,999,999`) maps to `1² + 9 × 9² = 730` in one step, and every subsequent value stays `≤ 243`—so the state space is tiny and bounded. |
| Only need to decide "hits `1` vs. loops", not remember every past value | Floyd's Fast & Slow Pointers detects the cycle in `O(1)` extra space without storing a `seen` set. |

**What this rules out:**
- **Unbounded divergence checks (arbitrary iteration caps):** Values can never grow to infinity; any 4-digit or larger number `n ≥ 10^(d-1)` maps to at most `81d`, which is strictly smaller than `10^(d-1)` for all `d ≥ 4` (e.g., `81 × 4 = 324 < 1000`). Hardcoding a magic iteration limit like "stop after 1000 steps" is fragile and misses the cycle structure.
- **String conversion on every step (`str(n)`):** Works functionally, but allocates strings and characters repeatedly when integer `divmod(v, 10)` does the same work in-place with zero heap allocations.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) loop `while n != 1: n = step(n)` assuming unhappy numbers somehow signal termination, or (b) store every visited value in a hash set `seen` to catch repeats.
- **Counterexample / Bottleneck:**
  - Without cycle tracking, `n = 2` produces `2 → 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4 → ...` and loops forever (TLE).
  - The hash-set approach (`seen = set()`) is completely correct and runs in `O(log n)` time, but uses extra memory proportional to the number of visited states (`O(log n)` in general for arbitrary-precision integers). Floyd's algorithm eliminates the hash set entirely for true `O(1)` space.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Think of the integers as nodes in a linked list where `node.next` is `step(node)`. Because every integer with 4+ digits strictly shrinks on the first step (`≤ 730` for 32-bit ints) and stays inside `[1, 243]` thereafter, the Pigeonhole Principle guarantees only two outcomes: reach the fixed point `1` (`step(1) == 1`), or enter a cycle not containing `1`. Detecting whether we hit `1` or a cycle is identical to linked-list cycle detection.
- **State / Invariant:**
  - `slow` tracks the sequence at index `k` (`step^k(n)`).
  - `fast` tracks the sequence at index `2k + 1` (`step^(2k+1)(n)`), starting one step ahead at `step(n)` so `slow != fast` initially whenever `n != 1`.
  - Loop invariant: While `fast != 1` and `slow != fast`, neither pointer has reached `1` and they have not yet collided on a cycle.
- **Transition / Progression:** Each iteration moves `slow` forward by `1` transition and `fast` forward by `2` transitions. Because `fast` moves strictly faster, if `1` is reachable, `fast` arrives at `1` first (at most half as many iterations as `slow`, and since `step(1) == 1`, `fast` stays pinned at `1` even if `step(fast)` lands on `1` on the first of its two hops). If `1` is unreachable, both enter the cycle and their modular distance shrinks by `1` each turn until `slow == fast`.

---

## 6. Visual Dry Run

### Happy Case: `n = 19` (`19 → 82 → 68 → 100 → 1`)
```text
Init:  slow = 19,  fast = step(19) = 82
Iter 1: fast != 1 and slow != fast
        slow = step(19)        = 82
        fast = step(step(82))  = step(68) = 100
Iter 2: fast != 1 and slow != fast
        slow = step(82)        = 68
        fast = step(step(100)) = step(1)  = 1   <-- fast hits 1!
Stop:   fast == 1  -->  return True
```

### Unhappy Cycle Case: `n = 2` (`2 → [4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4 ...]`)
```text
Step | slow | fast | Condition (fast != 1 and slow != fast)
-----+------+------+---------------------------------------
Init |    2 |    4 | True  (fast starts 1 step ahead)
  1  |    4 |   37 | True  (fast: 4 -> 16 -> 37)
  2  |   16 |   89 | True  (fast: 37 -> 58 -> 89)
  3  |   37 |   42 | True  (fast: 89 -> 145 -> 42)
  4  |   58 |    4 | True  (fast: 42 -> 20 -> 4)
  5  |   89 |   37 | True  (fast: 4 -> 16 -> 37)
  6  |  145 |   89 | True  (fast: 37 -> 58 -> 89)
  7  |   42 |   42 | False (slow == fast == 42: cycle caught!)
Stop:   fast == 1 is False  -->  return False
```

---

## 7. Implementation Blueprint
1. **Define the transition helper `step(value)`:**
   - Initialize `total = 0`.
   - While `value > 0`, split `value, digit = divmod(value, 10)` and add `digit * digit` to `total`.
   - Return `total`.
2. **Initialize two pointers:**
   - Set `slow = n` and `fast = step(n)`.
3. **Advance until termination:**
   - Loop while `fast != 1` and `slow != fast`:
     - Update `slow` to `step(slow)`.
     - Update `fast` to `step(step(fast))`.
4. **Finalize:**
   - Return whether `fast == 1`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n = 1`: `slow = 1` and `fast = step(1) = 1`. The loop exits immediately and `fast == 1` returns `True`.
  - `n = 2**31 - 1` (`2,147,483,647`): First step computes `2²+1²+4²+7²+4²+8²+3²+6²+4²+7² = 260`, immediately dropping into the small bounded state space with no overflow risk in Python.
  - Powers of 10 (`10`, `100`, `1000`): All map directly to `1` on the first `step`.
- **Implementation traps:**
  - **Initializing `slow = fast = n` with a `while slow != fast` loop:** The loop condition is immediately `False` on iteration `0`, so unhappy inputs like `n = 2` exit immediately without running! Either initialize `fast = step(n)` (cleanest) or use a do-while structure.
  - **Returning `slow != fast` instead of `fast == 1`:** Fails on `n = 1` (and whenever `slow` and `fast` happen to meet at `1`), because `slow == fast == 1` is a happy number, not a non-one cycle.
  - **Mutating the loop variable without saving digits properly:** Always update both `value` and `digit` via `divmod(value, 10)` so the loop strictly terminates.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `141. Linked List Cycle` | `run 141` | Uses the exact same Floyd's fast/slow pointer algorithm, traversing explicit `.next` node links instead of a computed `step(v)` function. |
| `142. Linked List Cycle II` | Not in repo | Extends Floyd's cycle detection from a boolean check to locating the exact entry node of the cycle. |
| `287. Find the Duplicate Number` | `run 287` | Another implicit functional graph (`i → nums[i]`) where Floyd's algorithm detects a cycle in `O(1)` space without a hash set. |
| `166. Fraction to Recurring Decimal` | Not in repo | Also detects a repeating cycle in a deterministic arithmetic sequence (long-division remainders), but uses a hash map because the exact index where the cycle begins is needed. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is it mathematically impossible for the digit-square-sum sequence to grow forever without repeating or hitting `1`?
2. Why should `fast` start at `step(n)` rather than `n`, and why must the return statement check `fast == 1` instead of `slow != fast`?
3. What is the time complexity of `isHappy(n)` in terms of `n`, and why does the cycle detection portion contribute only `O(1)` additional work for 32-bit integers?

</details>
