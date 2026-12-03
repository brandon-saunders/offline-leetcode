# Solution: Task Scheduler

## Baseline
- Count the frequency of every task label and find the maximum frequency `f` along with how many labels `c` tie for that maximum.
- Arrange the most frequent tasks into `f - 1` frames of length `n + 1` (each holding one copy of the max-frequency tasks plus cooldown slots), followed by a final tail of `c` tasks.
- This frame layout imposes a minimum schedule length of `(f - 1) * (n + 1) + c` intervals.
- If there are more total tasks than frame slots, the remaining tasks fill all idle gaps and expand the frames without creating new idles, so the answer is `len(tasks)`.
- Return `max(len(tasks), (f - 1) * (n + 1) + c)`.

## Complexity
**Time**: O(N)
- Counting task frequencies makes a single pass over all `N` tasks.
- Finding the maximum frequency and counting ties iterates over at most 26 distinct uppercase letters, which is O(1).

```python
counts = Counter(tasks)                                  # O(N) single pass
max_freq = max(counts.values())                          # O(1), at most 26 letters
tied = sum(c == max_freq for c in counts.values())       # O(1)
```

**Space**: O(1)
- The frequency map stores at most 26 entries for uppercase English letters.

```python
counts = Counter(tasks)  # O(1) space — at most 26 keys
```

## Code
<details>
<summary>Brute Force: Max-Heap + Cooldown Queue</summary>

```python
from collections import Counter, deque
from heapq import heapify, heappop, heappush


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        # Max-heap of remaining counts (negated for Python's min-heap)
        heap = [-count for count in Counter(tasks).values()]
        heapify(heap)
        cooldown = deque()  # (remaining_neg_count, ready_time)
        time = 0

        while heap or cooldown:
            time += 1
            if heap:
                remaining = heappop(heap) + 1  # Execute one copy of the most frequent task
                if remaining < 0:
                    cooldown.append((remaining, time + n))
            else:
                # Jump directly to when the earliest cooled-down task becomes ready
                time = cooldown[0][1]

            # Re-add any task whose cooldown has expired
            if cooldown and cooldown[0][1] == time:
                heappush(heap, cooldown.popleft()[0])

        return time

# Time:  O(N) — each task is pushed and popped at most once; heap size is at most 26 (O(log 26) = O(1))
# Space: O(1) — heap and cooldown queue each hold at most 26 task types
```

</details>

<details>
<summary>Optimized: Greedy Math Formula</summary>

```python
from collections import Counter


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = Counter(tasks)
        max_freq = max(counts.values())
        # Count how many task types share the maximum frequency
        tied = sum(count == max_freq for count in counts.values())
        # Schedule needs at least len(tasks) slots and at least (max_freq - 1) full frames + final tail
        return max(len(tasks), (max_freq - 1) * (n + 1) + tied)

# Time:  O(N) — single pass to count frequencies, O(1) over at most 26 task types
# Space: O(1) — frequency map holds at most 26 entries
```

</details>
