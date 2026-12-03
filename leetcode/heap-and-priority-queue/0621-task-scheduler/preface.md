# Preface: 621. Task Scheduler

> **Topic:** `heap-and-priority-queue` · **Difficulty:** Medium · **Core Pattern:** Frequency Counting & Greedy Frame Scheduling (or Max-Heap + Cooldown Queue)

---

## 1. Prerequisites & Core Concepts
### Frequency Counting & Greedy Frame Scheduling
- **What it is:** Counting how many times each task appears and using the highest-frequency tasks to build a rigid "skeleton" of evenly spaced time frames, then checking whether all remaining tasks fit inside the gaps or overflow past the skeleton.
- **How it works:** Because the cooldown `n` only constrains identical labels, the most frequent tasks strictly bottleneck the schedule. Arranging them first fixes the minimum number of cooldown gaps; every less-frequent task simply absorbs idle slots or appends cleanly without introducing new idles.
- **Key operations & costs:**
  - Count frequencies of `N` tasks: `O(N)` time, `O(1)` space (at most 26 uppercase letters).
  - Find maximum frequency `f` and count ties `c`: `O(26) = O(1)` time.
  - Evaluate closed-form lower bound `max(N, (f - 1) * (n + 1) + c)`: `O(1)` time.
- **Python toolkit:**
```python
from collections import Counter
```
  - `Counter(tasks)` tallies label frequencies in a single `O(N)` pass and returns a dict-like mapping of `{label: count}`.
  - `max(counts.values())` extracts the peak frequency `f`, and `sum(v == max_freq for v in counts.values())` counts how many distinct labels tie at `f`.

### Max-Heap + Cooldown Queue (Simulation Alternative)
- **What it is:** A priority-queue simulation that executes the currently available task with the largest remaining count at each tick, then parks it in a FIFO cooldown queue until `time + n`.
- **How it works:** Always running the most-remaining available task minimizes future clustering. Because every cooled-down task waits the exact same duration `n`, readiness timestamps are monotonically increasing—making a plain FIFO queue (`deque`) sufficient to track cooldown expiration.
- **Key operations & costs:** `heappush` / `heappop` take `O(log 26) = O(1)` per execution; `deque.append` / `deque.popleft` take `O(1)`. Total time is `O(N)` (jumping idle time directly to `cooldown[0][1]` avoids stepping through empty ticks), and space is `O(1)` (at most 26 task types).
- **Python toolkit:**
```python
from collections import Counter, deque
from heapq import heapify, heappop, heappush
```
  - Python's `heapq` is a min-heap; negate remaining counts (`-count`) to pop the highest remaining frequency first.
  - Store `(remaining_neg_count, ready_time)` in a `deque` so the earliest-ready task is always at `cooldown[0]`.

---

## 2. Problem Reframing
- **In plain English:** You have a multiset of CPU tasks labeled `A`–`Z` and can run them in any order, one per time slot, with the option to stay idle. Identical tasks must be separated by at least `n` other slots (tasks or idles). Find the shortest total number of time slots needed to finish every task.
- **Input → Output:** Given `tasks: list[str]` (nonempty, uppercase `A`–`Z`) and `n: int` (`0 <= n <= 100`), return an integer representing the minimum total intervals required. Every valid input has a finite answer at least `len(tasks)`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "You may reorder the tasks" + "Return the minimum number of intervals" | Order is unconstrained except by cooldown, and we only need the *length* (not the schedule itself)—strong cue for a greedy frequency-count formula or max-heap greedy. |
| "Each task is an uppercase English letter" (alphabet size ≤ 26) | Distinct task types are bounded by a constant `26`, so frequency maps and heaps stay `O(1)` space and `O(log 26) = O(1)` per operation. |
| `1 <= len(tasks) <= 10^4`, `0 <= n <= 100` | An `O(N)` frequency pass is trivial; even a simulation that skips idle jumps runs in `O(N)`. |
| "Two executions with the same label must have at least `n` intervening intervals" | Each occurrence of a label starts a window of size `n + 1` before that label may reappear. |

**What this rules out:**
- **Dynamic Programming / Backtracking:** Tracking remaining counts of up to 26 task types plus cooldown state creates an exponential state space; task identities are completely symmetric once frequencies are known.
- **Interval Scheduling / Sorting by Deadlines:** Tasks have no release times or deadlines—only pairwise separation between identical labels.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Process tasks greedily in arbitrary available order (or input order), picking whichever non-cooling task comes first, or simulating tick-by-tick without prioritizing the highest remaining frequency.
- **Counterexample / Bottleneck:** Consider `tasks = ["A", "A", "A", "B", "B", "C"]` with `n = 1`.
  - If you run lower-frequency tasks first (`B, C, B`), you are left with `["A", "A", "A"]`, forcing `B, C, B, A, idle, A, idle, A` → **8 intervals**.
  - Prioritizing the highest-frequency task (`A`) gives `A, B, A, B, A, C` → **6 intervals** (zero idles).
  - Similarly, a naive tick-by-tick simulation without fast-forwarding when the heap is empty wastes `O(N · n)` iterations on idle slots.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Suppose the highest frequency among all task labels is `f`, and `c` distinct labels tie for this maximum frequency. Lay down the first `f - 1` copies of one max-frequency label, leaving `n` slots after each copy. That creates `f - 1` consecutive **frames** of length `n + 1`, followed by a final **tail** holding the last copy of all `c` tied max-frequency tasks.
- **State / Invariant:**
  - `max_freq` (`f`): the maximum count of any single task label; dictates that we need at least `f - 1` cooldown gaps.
  - `tied` (`c`): the number of distinct labels with frequency `f`; every one of these `c` labels must appear in the final tail after the last full frame.
  - **Frame bound invariant:** No valid schedule can be shorter than `(f - 1) * (n + 1) + c` intervals, because the `c` tied tasks alone require at least `f - 1` blocks of width `n + 1` plus `c` final slots.
- **Transition / Progression:**
  - Case 1 (**Idle-bound**): If `c <= n + 1` and all remaining tasks fit inside the `(f - 1) * (n + 1 - c)` empty slots across the frames (filling column-by-column so no label repeats within distance `n`), the total length is exactly `(f - 1) * (n + 1) + c`.
  - Case 2 (**Task-bound**): If there are more tasks than frame slots (either because `c > n + 1` or many non-max tasks overflow the gaps), every frame expands past length `n + 1` by distributing extra tasks round-robin across the `f - 1` frames. Since every frame is already at least `n + 1` wide, expanding frames can *never* violate any cooldown—meaning **zero idle slots** are needed, and the exact answer is `len(tasks)`.
  - Combining both cases yields one exact formula: `max(len(tasks), (f - 1) * (n + 1) + c)`.

---

## 6. Visual Dry Run
**Example 1:** `tasks = ["A", "A", "A", "B", "B", "B"]`, `n = 2`

```text
Step 1: Count frequencies
  counts = {'A': 3, 'B': 3}
  max_freq (f) = 3
  tied     (c) = 2   (both 'A' and 'B' have count 3)

Step 2: Build (f - 1) = 2 frames of width (n + 1) = 3, plus final tail of size c = 2
  Frame 1 (width 3): [ A | B | idle ]
  Frame 2 (width 3): [ A | B | idle ]
  Final tail (c=2) : [ A | B ]

  Frame bound = (3 - 1) * (2 + 1) + 2 = 2 * 3 + 2 = 8

Step 3: Compare against total tasks
  len(tasks) = 6
  Answer = max(6, 8) = 8   --> Schedule: A, B, idle, A, B, idle, A, B
```

**Why `max(len(tasks), ...)` matters — Example 2:** `tasks = ["A", "C", "A", "B", "D", "B"]`, `n = 1`

```text
  counts = {'A': 2, 'B': 2, 'C': 1, 'D': 1}
  max_freq = 2, tied = 2
  Frame bound = (2 - 1) * (1 + 1) + 2 = 4   (Frame 1: [A, B], Tail: [A, B])
  Extra tasks 'C' and 'D' expand Frame 1 to [A, B, C, D], Tail: [A, B] -> 0 idles!
  Answer = max(len(tasks)=6, frame_bound=4) = 6
```

---

## 7. Implementation Blueprint
1. **Initialize:** Tally the frequency of each task label in `tasks` using a frequency counter (`Counter`).
2. **Main computation:** Find `max_freq`, the maximum count across all task labels, and compute `tied`, the number of labels whose count equals `max_freq`.
3. **Compute frame bound:** Evaluate `(max_freq - 1) * (n + 1) + tied` to get the minimum intervals dictated by the most frequent tasks and cooldown `n`.
4. **Finalize:** Return the larger of `len(tasks)` and the frame bound so overflowing tasks naturally yield `len(tasks)` with zero idle slots.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n == 0`: Cooldown is zero, so `(f - 1) * 1 + c <= len(tasks)` always; `max(len(tasks), ...)` cleanly returns `len(tasks)`.
  - Single task (`len(tasks) == 1`): `f = 1, c = 1` → `(1 - 1) * (n + 1) + 1 = 1`; works for any `n`.
  - All tasks identical (`["A", "A", "A"], n = 2`): `f = 3, c = 1` → `2 * 3 + 1 = 7` (`A, idle, idle, A, idle, idle, A`).
  - More tied max tasks than frame width (`c > n + 1`, e.g., `["A","B","C","A","B","C"], n = 1`): `f = 2, c = 3` → frame bound `1 * 2 + 3 = 5`, while `len(tasks) = 6`; `max(6, 5) = 6` handles this automatically!
- **Implementation traps:**
  - **Forgetting `max(len(tasks), ...)`:** Returning only `(f - 1) * (n + 1) + c` undercounts whenever `c > n + 1` or leftover tasks exceed the idle gaps.
  - **Using `n` instead of `n + 1` for frame width:** A cooldown of `n` means `n` *intervening* slots, so the distance from one `A` to the next `A` is `n + 1`.
  - **Forgetting tied max-frequency tasks (`+ 1` instead of `+ tied`):** If both `A` and `B` appear `f` times, *both* need a slot in the final tail.
  - **Heap-simulation off-by-one:** If implementing the max-heap + queue variant, a task executed at tick `t` becomes available again *after* tick `t + n` (ready to run at `t + n + 1`), so re-push it when `cooldown[0][1] == time` at the end of tick `t + n`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `767. Reorganize String` | Not in repo | Special case of `n = 1` cooldown where you must *construct* the rearranged string (with zero idle slots allowed) instead of returning the minimum length. |
| `1834. Single-Threaded CPU` | Not in repo | Another CPU task-scheduling problem using a min-heap and time fast-forwarding when the CPU is idle, but tasks have explicit enqueue times and processing durations. |
| `630. Course Schedule III` | Not in repo | Greedy scheduling with a max-heap, except courses have deadlines and durations rather than identical-label cooldowns. |
| `649. Dota2 Senate` | Not in repo | Round-based queue simulation where actors cycle back into a FIFO queue after acting, echoing the cooldown-queue mechanics of the heap variant. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In the formula `max(len(tasks), (f - 1) * (n + 1) + c)`, what do `f`, `c`, and `n + 1` represent geometrically, and why does `len(tasks)` ever beat the frame expression?
2. Why can you place extra tasks beyond the frame capacity without ever introducing new idle intervals?
3. If you solve this with a max-heap and a cooldown queue instead of the math formula, why is a plain FIFO `deque` (rather than a second heap) enough to track when tasks leave cooldown?

</details>
