# Preface: 739. Daily Temperatures

> **Topic:** `stack` · **Difficulty:** Medium · **Core Pattern:** Monotonic Decreasing Stack

---

## 1. Prerequisites & Core Concepts

### Monotonic Decreasing Stack (Unresolved Index Stack)
- **What it is:** A Last-In, First-Out (LIFO) stack of **day indices** whose temperatures are kept in **monotonically nonincreasing** order from bottom to top (`temperatures[stack[0]] >= temperatures[stack[1]] >= ...`).
- **How it works:** As you scan days left to right, any day that hasn't seen a strictly warmer day yet waits on the stack. The moment a warmer day `i` arrives, it resolves **every** cooler day sitting on top of the stack in reverse chronological order—and because `i` is the first day to beat them, `i - prev` is guaranteed to be their exact shortest wait time.
- **Key operations & costs:**

| Operation | Complexity | Role Here |
| --- | --- | --- |
| `pending.append(i)` | O(1) amortized | Record day `i` as waiting for a warmer future day |
| `pending.pop()` | O(1) | Resolve the most recent cooler waiting day |
| `temperatures[pending[-1]] < temp` | O(1) | Check whether today is strictly warmer than the stack top |

- **Python toolkit:** This problem uses only Python built-ins—no standard-library imports are needed:
  - `list` as a stack of integer indices (`pending.append(i)`, `pending.pop()`, `pending[-1]`).
  - `[0] * len(temperatures)` pre-fills the answer array with `0` so days with no warmer future day never need post-processing.
  - `enumerate(temperatures)` yields `(i, temperature)` pairs cleanly in a single pass.

---

## 2. Problem Reframing
- **In plain English:** Given daily temperatures in chronological order, compute for each day how many days into the future you must wait until a **strictly warmer** day arrives. If no future day is strictly warmer, record `0`.
- **Input → Output:** Given `temperatures: list[int]`, return `answer: list[int]` of the same length where `answer[i]` is the smallest positive offset `j - i` with `j > i` and `temperatures[j] > temperatures[i]`, or `0` if no such `j` exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "How many days forward ... for a strictly warmer temperature" | Next Strictly Greater Element distance (`j - i`) → Monotonic decreasing stack of indices |
| `1 <= temperatures.length <= 10^5` | Rules out O(n^2) forward scanning (`5 × 10^9` steps); requires O(n) time |
| "Equal temperatures are not warmer" | Pop condition must be strictly `<`, allowing equal temperatures to stack together |
| "Return zero if there is no warmer future day" | Pre-initialize `answer = [0] * n` so unresolved indices left on the stack need no cleanup |

**What this rules out:**
- **Sliding window:** The wait distance is unbounded and non-monotonic across starting days (day `2` can wait 4 days while day `4` waits only 1 day).
- **Sorting / Heap by temperature:** While a min-heap of `(temp, index)` also resolves smaller values, a monotonic stack exploits arrival order to achieve O(n) instead of O(n log n).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** For each day `i`, scan forward `j = i + 1, i + 2, ...` until finding `temperatures[j] > temperatures[i]`, then set `answer[i] = j - i`.
- **Counterexample / Bottleneck:**
  - **O(n^2) time blowup:** Consider a nonincreasing array of length `n = 10^5`, such as `[100, 99, 98, ..., 30, 30, ..., 30]`. Every day `i` scans all the way to the end without finding a warmer day, performing `n(n - 1) / 2 ≈ 5 × 10^9` comparisons (Time Limit Exceeded).
  - **Storing temperatures instead of indices:** Pushing raw temperatures onto the stack tells you *when* a cooler day gets beaten, but loses both *which* index in `answer` to fill and how to compute the distance `i - prev`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Invert the question from *"For day `i`, look forward to find a warmer day"* to *"When day `i` arrives, look **backward** at all unresolved earlier days that day `i` just beat."* Earlier days that are still waiting **must** have nonincreasing temperatures—otherwise a warmer later day would have already popped the cooler earlier day!
- **State / Invariant:**
  - `pending`: stack of unresolved day indices `i_0 < i_1 < ... < i_k` whose temperatures satisfy `temperatures[i_0] >= temperatures[i_1] >= ... >= temperatures[i_k]`.
  - Every index popped from `pending` has already received its exact final answer in `answer`.
- **Transition / Progression:**
  - At day `i` with `temperature`: while `pending` is non-empty and `temperatures[pending[-1]] < temperature`, pop `prev` and record `answer[prev] = i - prev`.
  - Push `i` onto `pending` (preserving the nonincreasing invariant because everything warmer-or-equal stays underneath it).
  - Because each of the `n` indices is pushed once and popped at most once, the nested `while` loop does at most `n` total pops across the entire run → **O(n) time**.

---

## 6. Visual Dry Run
Trace on Example 1: `temperatures = [73, 74, 75, 71, 69, 72, 76, 73]`:

```text
Day i | Temp | Action                                   | Stack (idx:temp)         | answer
------+------+------------------------------------------+--------------------------+------------------------
  0   |  73  | empty -> push 0                          | [0:73]                   | [0, 0, 0, 0, 0, 0, 0, 0]
  1   |  74  | 73<74 -> pop 0, ans[0]=1-0=1; push 1     | [1:74]                   | [1, 0, 0, 0, 0, 0, 0, 0]
  2   |  75  | 74<75 -> pop 1, ans[1]=2-1=1; push 2     | [2:75]                   | [1, 1, 0, 0, 0, 0, 0, 0]
  3   |  71  | 75>=71 -> push 3                         | [2:75, 3:71]             | [1, 1, 0, 0, 0, 0, 0, 0]
  4   |  69  | 71>=69 -> push 4                         | [2:75, 3:71, 4:69]       | [1, 1, 0, 0, 0, 0, 0, 0]
  5   |  72  | 69<72 -> pop 4, ans[4]=5-4=1             |                          |
      |      | 71<72 -> pop 3, ans[3]=5-3=2             |                          |
      |      | 75>=72 -> stop; push 5                   | [2:75, 5:72]             | [1, 1, 0, 2, 1, 0, 0, 0]
  6   |  76  | 72<76 -> pop 5, ans[5]=6-5=1             |                          |
      |      | 75<76 -> pop 2, ans[2]=6-2=4; push 6     | [6:76]                   | [1, 1, 4, 2, 1, 1, 0, 0]
  7   |  73  | 76>=73 -> push 7                         | [6:76, 7:73]             | [1, 1, 4, 2, 1, 1, 0, 0]
------+------+------------------------------------------+--------------------------+------------------------
Final: [1, 1, 4, 2, 1, 1, 0, 0]  (days 6 and 7 remain on stack with default 0)
```

*Key decision on Day 5 (`72`):* It resolves both Day 4 (`69`) and Day 3 (`71`) in one sweep, then stops at Day 2 (`75`) because `75 >= 72`, leaving `[2:75, 5:72]` monotonically nonincreasing.

---

## 7. Implementation Blueprint
1. **Initialize:** Create `answer = [0] * len(temperatures)` and an empty stack `pending`.
2. **Main loop:** Iterate over `(i, temperature)` using `enumerate(temperatures)`.
3. **Resolve cooler earlier days:** While `pending` is non-empty and `temperatures[pending[-1]] < temperature`:
   - Pop `previous` from `pending`.
   - Set `answer[previous] = i - previous`.
4. **Track current day:** Append `i` to `pending`.
5. **Finalize:** Return `answer` after the loop (any days left in `pending` have no warmer future day and retain `0`).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **Single day** (`[70]`): returns `[0]`.
  - **All equal temperatures** (`[70, 70, 70]`): no day is *strictly* warmer → `[0, 0, 0]`.
  - **Strictly decreasing** (`[90, 80, 70, 60]`): nothing ever pops; stack grows to size `n` (O(n) worst-case space) → `[0, 0, 0, 0]`.
  - **Strictly increasing** (`[30, 40, 50, 60]`): each day immediately pops the previous day; stack never holds more than 1 element → `[1, 1, 1, 0]`.
- **Implementation traps:**
  - **Using `<=` instead of `<`:** Treats equal temperatures as "warmer"; on `[70, 70]`, `<=` wrongly outputs `[1, 0]` instead of `[0, 0]`.
  - **Recording `temperature` instead of `i - previous`:** The prompt asks for the **number of days to wait**, not the warmer temperature value.
  - **Confusing stack contents:** Remember `pending` holds **indices**, so compare `temperatures[pending[-1]] < temperature`, NOT `pending[-1] < temperature`.
  - **Thinking a `while` inside a `for` is O(n^2):** Amortized analysis proves O(n) total work since each index is pushed once and popped at most once.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `503. Next Greater Element II` | Not in repo | Exact same monotonic decreasing stack, extended to a circular array via a `2n` modulo pass and returning values instead of wait distances. |
| `901. Online Stock Span` | Not in repo | Streaming mirror image: looks *backward* for the previous strictly greater price and reports the span length online. |
| `853. Car Fleet` | `run 853` | Applies a monotonic stack over sorted car positions and arrival times to determine which trailing cars merge into slower fleets ahead. |
| `84. Largest Rectangle in Histogram` | `run 84` | Uses a monotonic increasing stack to find nearest strictly smaller boundaries on both sides of each bar. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we store **indices** rather than **temperatures** on the monotonic stack?
2. Why is the overall time complexity O(n) even though there is a `while` loop nested inside the `for` loop?
3. What invariant holds on the temperatures of the indices inside `pending`, and why does equal temperature (`temperatures[top] == temp`) stay on the stack?

</details>
