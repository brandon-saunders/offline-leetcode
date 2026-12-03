# Solution: Last Stone Weight

## Baseline
- Negate all stone weights and call `heapify` to build a max-heap in linear time.
- While at least two stones remain in the heap, pop the two heaviest stones `heavier` and `lighter`.
- If their weights differ, push `-(heavier - lighter)` back onto the heap.
- Return the weight of the last remaining stone, or `0` if the heap is empty.

## Complexity
**Time**: O(n log n)
- Building the initial heap with `heapify` takes O(n) time.
- Each smash removes at least one stone, so at most `n - 1` iterations run, each performing up to three O(log n) heap operations.

```python
while len(heap) >= 2:                  # at most n - 1 iterations
    heavier = -heappop(heap)           # O(log n)
    lighter = -heappop(heap)           # O(log n)
    if heavier != lighter:
        heappush(heap, -(heavier - lighter))  # O(log n)
```

**Space**: O(n)
- The max-heap stores up to `n` negated stone weights.

```python
heap = [-weight for weight in stones]  # O(n) space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        arr = list(stones)
        while len(arr) >= 2:
            # Sort to bring the two heaviest stones to the end
            arr.sort()
            heavier = arr.pop()
            lighter = arr.pop()
            if heavier != lighter:
                arr.append(heavier - lighter)

        return arr[0] if arr else 0

# Time:  O(n² log n) — up to n - 1 iterations, each sorting up to n stones
# Space: O(n)        — copies the input list
```

</details>

<details>
<summary>Optimized: Max-Heap</summary>

```python
from heapq import heapify, heappop, heappush


class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        # Negate weights so Python's min-heap behaves as a max-heap
        heap = [-weight for weight in stones]
        heapify(heap)

        while len(heap) >= 2:
            heavier = -heappop(heap)
            lighter = -heappop(heap)
            # Re-insert the leftover fragment if the two stones do not cancel out
            if heavier != lighter:
                heappush(heap, -(heavier - lighter))

        return -heap[0] if heap else 0

# Time:  O(n log n) — O(n) heapify plus at most n - 1 smashes at O(log n) each
# Space: O(n)       — stores negated weights in the heap
```

</details>
