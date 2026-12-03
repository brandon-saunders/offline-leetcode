# Preface: 1046. Last Stone Weight

> **Topic:** `heap-and-priority-queue` · **Difficulty:** Easy · **Core Pattern:** Max-Heap Simulation

---

## 1. Prerequisites & Core Concepts

### Binary Heap (Max-Heap via Negation)
- **What it is:** A binary heap is a complete binary tree stored compactly in an array where every parent satisfies an ordering invariant relative to its children. In a **max-heap**, the largest element is always at index `0`.
- **How it works:** Inserting an item appends it to the end of the array and "sifts up" along its ancestors until the heap property holds. Popping the root moves the last element to index `0` and "sifts down" along the smaller/larger child. Converting an unsorted list into a valid heap bottom-up (`heapify`) visits half the nodes with mostly short sifts, running in linear time.
- **Key operations & costs:**
  - `heapify(arr)`: Build a heap in-place — `O(n)`
  - `heappush(heap, x)`: Insert an element — `O(log n)`
  - `heappop(heap)`: Extract the extreme (min/max) element — `O(log n)`
  - `heap[0]`: Peek at the extreme element — `O(1)`
- **Python toolkit:**
```python
from heapq import heapify, heappop, heappush
```
  - Python's `heapq` module implements a **min-heap** only. To simulate a **max-heap** for numeric weights, negate every value before inserting (`-w`) and negate it back upon popping (`-heappop(heap)`).
  - `heapify(list)` mutates the list **in-place** and returns `None` — never write `heap = heapify(heap)`.

---

## 2. Problem Reframing
- **In plain English:** You have a bag of stones with positive integer weights. On every turn, remove the two heaviest stones and collide them: if they weigh the same, both vanish; otherwise, put back a single stone weighing their positive difference. Keep going until fewer than two stones remain.
- **Input → Output:** Given a non-empty list of positive integers `stones`, return the integer weight of the last remaining stone, or `0` if every stone is destroyed.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Repeatedly smash the two heaviest stones" | Dynamic repeated extraction of the current maximum — the textbook priority-queue (max-heap) signature |
| Leftover stone `heavier - lighter` is re-inserted into the pool | The set of candidates mutates every step, so a static one-time sort cannot keep elements ordered |
| `1 <= len(stones) <= 30` and `1 <= stones[i] <= 1000` | Even `O(n^2 log n)` passes here, but `O(n log n)` via a max-heap is the clean, scalable pattern tested in interviews |
| Only the top 2 elements are needed at each step | Full sorted order is unnecessary; maintaining partial order via a heap cuts per-step work from `O(n log n)` to `O(log n)` |

**What this rules out:**
- **Sorting once without re-ordering:** Inserting a leftover weight breaks sorted order because the remainder can fall anywhere among the remaining stones.
- **Dynamic programming / subset sum:** The problem does not ask you to *choose* which stones to smash (unlike minimizing the final weight); the rules deterministically force you to smash the two heaviest stones every turn.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two common instincts trip learners up:
  1. **Sort once and work backward**, popping the last two elements and appending the leftover back onto the end of the array.
  2. **Re-sort the entire array every turn** (`arr.sort()` inside the loop).
- **Counterexample / Bottleneck:**
  - **Why "sort once + append leftover" gives the wrong answer:** Take `stones = [3, 4, 5, 8, 9]`.
    - *Naive (no re-ordering):* Pop `9` and `8` -> append `1` -> `[3, 4, 5, 1]`. Next, popping the last two smashes `5` and `1` (ignoring `4`!) -> append `4` -> `[3, 4, 4]`. Then `4` and `4` cancel -> returns `3`.
    - *Actual rules:* Smash `9` & `8` -> `1` (`{5, 4, 3, 1}`); smash `5` & `4` -> `1` (`{3, 1, 1}`); smash `3` & `1` -> `2` (`{2, 1}`); smash `2` & `1` -> `1`. The true answer is `1`, not `3`.
  - **Why "re-sort every turn" is suboptimal:** Up to `n - 1` turns each cost `O(n log n)` to sort, yielding `O(n^2 log n)` total time instead of `O(n log n)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Each turn only asks two questions of the stone collection: "Give me the largest weight (twice)" and "Insert one new weight." A max-heap answers both in `O(log n)` time while guaranteeing that at least one stone disappears every turn.
- **State / Invariant:** At the start of every loop iteration, `heap` contains the negated weights of **all currently surviving stones** and satisfies the min-heap property — so `-heap[0]` is always the heaviest remaining stone.
- **Transition / Progression:**
  - Each smash pops 2 stones and pushes at most 1 stone back, so `len(heap)` strictly decreases by `1` (unequal weights) or `2` (equal weights) per iteration.
  - Because `len(heap)` starts at `n` and drops by at least `1` each step, the loop terminates in at most `n - 1` iterations, leaving `len(heap)` equal to either `1` or `0`.

---

## 6. Visual Dry Run
Trace on Example 1: `stones = [2, 7, 4, 1, 8, 1]`.
*(Shown below as logical max-heap weights in descending order for clarity; internally Python stores negated values so `heappop` yields the heaviest stone.)*

```text
Initial:  stones = [2, 7, 4, 1, 8, 1]
          heapify negated -> logical max-heap: {8, 7, 4, 2, 1, 1}   (size = 6)

Step 1:   pop heavier = 8, lighter = 7
          8 != 7  -->  push (8 - 7) = 1
          logical max-heap: {4, 2, 1, 1, 1}                         (size = 5)

Step 2:   pop heavier = 4, lighter = 2
          4 != 2  -->  push (4 - 2) = 2
          logical max-heap: {2, 1, 1, 1}                            (size = 4)

Step 3:   pop heavier = 2, lighter = 1
          2 != 1  -->  push (2 - 1) = 1
          logical max-heap: {1, 1, 1}                               (size = 3)

Step 4:   pop heavier = 1, lighter = 1
          1 == 1  -->  both destroyed! (push nothing)  <-- key branch
          logical max-heap: {1}                                     (size = 1)

Stop:     size < 2  -->  return -heap[0] = 1
```

---

## 7. Implementation Blueprint
1. **Initialize:** Build a list of negated stone weights `[-w for w in stones]` and turn it into a heap in-place with `heapify`.
2. **Main loop:** Continue while the heap holds at least `2` elements.
3. **Update / Transition:**
   - Pop the heaviest stone and un-negate it (`heavier`).
   - Pop the second heaviest stone and un-negate it (`lighter`).
   - Since `heavier >= lighter`, if they are not equal, push the negated difference `-(heavier - lighter)` back onto the heap.
4. **Finalize:** If the heap is non-empty, return its sole remaining weight un-negated (`-heap[0]`); otherwise return `0`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single stone (`stones = [1]`): The `while len(heap) >= 2` loop runs zero times and immediately returns `-heap[0] = 1`.
  - All stones cancel out (`stones = [5, 5]`): After the final smash, the heap becomes empty. Reading `heap[0]` unconditionally raises `IndexError` — always guard with `if heap else 0`.
  - Duplicate maximum weights (`stones = [4, 4, 2]`): Both `4`s pop first and vanish, leaving `2`.
- **Implementation traps:**
  - **Sign-flip bug on re-insertion:** Pushing `heavier - lighter` (positive) instead of `-(heavier - lighter)` (negative) breaks the max-heap invariant because positive numbers sink to the bottom of the min-heap.
  - **Pushing zero differences:** Pushing `0` when `heavier == lighter` creates ghost stones of weight `0` that keep `len(heap) >= 2` unnecessarily (though `0` won't beat positive stones, it breaks the size invariant and can cause extra work or wrong logic if checks assume positive weights).
  - **Mutating return value of `heapify`:** `heap = heapify(heap)` sets `heap` to `None`. Call `heapify(heap)` as a standalone statement.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `703. Kth Largest Element in a Stream` | `run 703` | Uses a min-heap of fixed size `k` to track the `k`-th largest value dynamically, contrasting with `1046`'s full max-heap |
| `215. Kth Largest Element in an Array` | `run 215` | Extracts the `k`-th largest element via a heap (or Quickselect), without re-inserting mutated elements |
| `621. Task Scheduler` | `run 621` | Repeatedly pops the highest-frequency task from a max-heap and re-inserts decremented counts after a cooldown |
| `767. Reorganize String` | Not in repo | Greedily pops the top-2 most frequent characters from a max-heap and pushes back remaining counts — very close to smashing two stones |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does `heapify` run in `O(n)` time while pushing `n` items one by one takes `O(n log n)`, and what is the overall time complexity of this problem either way?
2. Why does sorting `stones` once and appending `heavier - lighter` to the back fail — can you recall a small counterexample?
3. What two bugs happen if you forget to negate the leftover difference when pushing it back onto Python's `heapq`, or if you forget to check whether the heap is empty at the end?

</details>
