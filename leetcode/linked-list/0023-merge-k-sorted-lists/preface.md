# Preface: 23. Merge k Sorted Lists

> **Topic:** `linked-list` · **Difficulty:** Hard · **Core Pattern:** Divide & Conquer Pairwise Merge (and Min-Heap Frontier)

---

## 1. Prerequisites & Core Concepts

### Bottom-Up Divide & Conquer (Pairwise Merging)
- **What it is:** A tournament-bracket strategy that merges `k` sorted lists in pairs—round 1 reduces `k` lists to `⌈k / 2⌉`, round 2 to `⌈k / 4⌉`, and so on until only `1` merged list remains.
- **How it works:** Instead of merging lists one by one into a growing accumulator (which re-scans early nodes `O(k)` times), pairing halves the number of active lists every round. That caps the number of rounds at `⌈log₂ k⌉`. Because every node in the entire input is visited at most once per round, total time is `O(N log k)` where `N` is the total number of nodes. Doing this **bottom-up** in place on the `lists` array with a doubling `step` (`1, 2, 4, ...`) achieves **`O(1)` extra space**—no recursion stack and no auxiliary array.
- **Key operations & costs:**
  - Two-list in-place merge of lengths `a` and `b`: `O(a + b)` time, `O(1)` space
  - One full round across all pairs: `O(N)` time
  - Total across `⌈log₂ k⌉` rounds: `O(N log k)` time, `O(1)` auxiliary space

### Alternative: Min-Heap (Priority Queue) Frontier
- **What it is:** A binary min-heap holding at most `k` entries—the current front node of each non-empty list.
- **How it works:** At any moment, the globally smallest unmerged node must be the head of one of the `k` remaining lists. Popping the minimum from the heap takes `O(log k)`, and pushing that node's `.next` (if non-`None`) keeps the frontier size `<= k`. Across `N` total nodes, this runs in `O(N log k)` time and `O(k)` space.
- **Key operations & costs:**
  - `heapify(frontier)` on `<= k` heads: `O(k)`
  - `heappop` / `heappush`: `O(log k)` per node (`O(N log k)` total)
- **Python toolkit:**
```python
from heapq import heapify, heappop, heappush
```
  - Python's `heapq` compares tuples element by element. Because `ListNode` does **not** implement `<`, pushing `(node.val, node)` raises `TypeError: '<' not supported between instances of 'ListNode' and 'ListNode'` whenever two nodes share the same `.val`.
  - **Tie-breaker idiom:** Store `(node.val, list_index, node)` in the heap. Since at most one node from each list is ever in the heap at the same time, `list_index` is strictly unique and guarantees Python never compares `ListNode` objects directly.

---

## 2. Problem Reframing
- **In plain English:** You have `k` individually sorted singly linked lists. Combine all of their nodes into a single sorted singly linked list, keeping all duplicates.
- **Input → Output:** Array `lists` of `k` linked-list heads (`0 <= k <= 10^4`, any entry may be `None`, total nodes `N <= 10^4`) → head of one nondecreasing linked list containing all `N` nodes (or `None` if `lists` is empty or contains only empty lists).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "`k` singly linked lists, each sorted in ascending order" | Generalizes 2-way merge (`21. Merge Two Sorted Lists`) to `k`-way merge; exploit pre-sortedness to hit `O(N log k)` rather than `O(N log N)`. |
| `0 <= k <= 10^4` and total nodes `N <= 10^4` | `O(N · k)` sequential merging can reach `10^8` operations and TLE, whereas `O(N log k)` is only `~1.3 × 10^5` operations. |
| "An empty input list is represented by `None`" and `lists = []` / `[[]]` | Must guard against both `len(lists) == 0` and `None` elements inside `lists`. |
| Linked lists (splicing `.next` pointers) | Bottom-up pairwise merging splices existing nodes in `O(1)` auxiliary space without allocating new nodes or a heap. |

**What this rules out:**
- **Merge sequentially one-by-one (`acc = merge(acc, lists[i])`):** Re-scans earlier lists up to `k` times → `O(N · k)` worst-case time.
- **Collect all values and sort (`values.sort()`):** Takes `O(N log N)` time and `O(N)` space, ignoring that each input list is already sorted (when `k << N`, `log k` is much smaller than `log N`).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Start with `merged = None` and loop `for head in lists: merged = merge_two(merged, head)`.
- **Counterexample / Bottleneck:**
  - Suppose `k = 10,000` lists each contain `1` node: `[1], [2], [3], ..., [10000]` (so `N = 10,000`).
  - On step `i`, `merged` has length `i` and `lists[i]` has length `1`, so `merge_two` scans all `i` nodes of `merged` before appending `lists[i]`.
  - Total work is `1 + 2 + 3 + ... + 9,999 ≈ 5 × 10^7` pointer steps (`O(N · k)`), compared to `~10,000 × 14 = 1.4 × 10^5` for pairwise merging or a min-heap!
  - Even with equal-length lists of length `L = N / k`, list `0` is merged `k - 1` times, list `1` is merged `k - 2` times, giving `O(L · k^2) = O(N · k)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Make every merge balance its workload like a knockout tournament. If every list only participates in one merge per round, the number of lists drops by half each round (`k → k/2 → k/4 → ... → 1`), so each node is touched at most `⌈log₂ k⌉` times total—never `k` times.
- **State / Invariant (Bottom-Up Divide & Conquer):** At the start of a round with stride `step` (a power of 2: `1, 2, 4, ...`):
  - For every multiple `i` of `step`, `lists[i]` holds the correctly sorted merge of the original sub-range `lists[i .. min(i + step, n) - 1]`.
  - Every node in the input belongs to exactly one active list at an index `0, step, 2*step, ...`.
- **Transition / Progression:** For `i = 0, 2*step, 4*step, ...` while `i + step < n`, merge `lists[i]` with `lists[i + step]` using an `O(1)`-space two-pointer splice and store the result back into `lists[i]`. If an active list at the end has no partner (`i + step >= n`), it naturally stays at `lists[i]` and gets picked up in a later round. Doubling `step *= 2` preserves the invariant until `step >= n`, at which point `lists[0]` holds the merge of all `lists[0 .. n - 1]`.

---

## 6. Visual Dry Run
Trace on **Example 1**: `lists = [[1, 4, 5], [1, 3, 4], [2, 6]]` (`n = 3`). Expected: `[1, 1, 2, 3, 4, 4, 5, 6]`.

```text
Initial array (n = 3):
  lists[0] = 1 -> 4 -> 5
  lists[1] = 1 -> 3 -> 4
  lists[2] = 2 -> 6

Round 1 (step = 1, pair indices i and i + 1, increment i by 2):
  i = 0: merge lists[0] (1->4->5) & lists[1] (1->3->4)
         ==> lists[0] = 1 -> 1 -> 3 -> 4 -> 4 -> 5
  i = 2: 2 >= n - step (2) -> no partner; lists[2] carries over untouched!

  Active lists after Round 1 (indices 0, 2):
    lists[0] = 1 -> 1 -> 3 -> 4 -> 4 -> 5
    lists[2] = 2 -> 6

Round 2 (step = 2, pair indices i and i + 2, increment i by 4):
  i = 0: merge lists[0] (1->1->3->4->4->5) & lists[2] (2->6)
         ==> lists[0] = 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6

step becomes 4 (>= n = 3) -> loop ends!
Return lists[0]: 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
```

Key decision in **Round 1**: Because `n = 3` is odd, `lists[2]` sits out Round 1 with zero extra work and cleanly merges with `lists[0]` in Round 2 when `step` doubles to `2`.

---

## 7. Implementation Blueprint
1. **Handle empty input:** If `lists` is empty, return `None` immediately.
2. **Define a 2-list merge helper (`merge_two(a, b)`):**
   - Use a `sentinel` node and `tail` pointer to splice the smaller head node of `a` or `b` onto `tail.next` until one list runs out.
   - Attach the remaining non-`None` list directly to `tail.next` and return `sentinel.next`.
3. **Run bottom-up pairwise rounds:**
   - Initialize `step = 1` and `n = len(lists)`.
   - While `step < n`:
     - Loop `i` from `0` up to `n - step` (exclusive) in increments of `step * 2`.
     - Replace `lists[i]` with `merge_two(lists[i], lists[i + step])`.
     - Double `step` (`step *= 2`).
4. **Finalize:** Return `lists[0]` (which is `None` if every input list was `None`).

*(Min-Heap alternative: build `frontier = [(h.val, idx, h) for idx, h in enumerate(lists) if h is not None]`, call `heapify(frontier)`, then repeatedly pop the smallest node, append to `tail`, and push `(node.next.val, idx, node.next)` when `node.next` exists.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `lists = []`: Must check `if not lists: return None` before indexing `lists[0]`.
  - `lists = [[]]` or `lists = [None, None]`: `merge_two(None, None)` cleanly returns `None`, so `lists[0]` is `None`.
  - Single list `lists = [[1, 2]]` (`n = 1`): `step < n` (`1 < 1`) is immediately `False`, returning `lists[0]` untouched in `O(1)`.
  - Odd `k` at multiple rounds (e.g., `k = 5` → active counts `5 → 3 → 2 → 1`): Stopping the inner loop at `n - step` prevents `IndexError` on `lists[i + step]`.
- **Implementation traps:**
  - **Wrong loop stride:** Incrementing `i` by `step` instead of `step * 2` re-merges already-consumed slots (`lists[1]` into `lists[2]`) and duplicates nodes—creating cycles or corrupting counts!
  - **Heap tie-breaker bug (Min-Heap approach):** Pushing `(node.val, node)` without a unique tie-breaker (`index`) crashes with `TypeError` as soon as two lists have equal values (which happens immediately in Example 1 with two `1`s).
  - **Forgetting `tail.next = None` (Min-Heap approach):** Usually harmless since the last popped node has `.next is None`, but explicitly setting `tail.next = None` guarantees no stray links remain.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `21. Merge Two Sorted Lists` | `run 21` | The exact 2-way merge building block called inside every round of divide-and-conquer here. |
| `148. Sort List` | Not in repo | Applies the same `O(N log N)` divide-and-conquer merge-sort paradigm to a single unsorted linked list rather than `k` pre-sorted lists. |
| `632. Smallest Range Covering Elements from K Lists` | Not in repo | Uses the exact same `k`-way min-heap frontier (`(val, list_idx, ...)`), while also tracking the current frontier maximum to minimize range width. |
| `378. Kth Smallest Element in a Sorted Matrix` | Not in repo | Treats sorted matrix rows as `k` sorted streams and uses a `k`-way min-heap frontier (or binary search on value) to pull elements in sorted order. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does merging `k` lists sequentially one-by-one take `O(N · k)` time, whereas pairwise bottom-up merging takes `O(N log k)` time?
2. In the bottom-up loop `for i in range(0, n - step, step * 2)`, why must the stride be `step * 2` and the upper bound `n - step`?
3. If you solve this with Python's `heapq`, what exact error occurs if you push `(node.val, node)` on `lists = [[1, 4], [1, 3]]`, and how do you fix it?

</details>
