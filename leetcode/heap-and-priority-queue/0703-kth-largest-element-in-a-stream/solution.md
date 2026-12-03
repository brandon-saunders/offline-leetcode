# Solution: Kth Largest Element in a Stream

## Baseline
- Maintain a min-heap containing only the `k` largest elements seen so far.
- In `__init__`, insert every initial value into the heap and evict the minimum whenever the heap size exceeds `k`.
- On each `add(val)` call, push `val` onto the min-heap and pop the minimum if the heap now has more than `k` elements.
- Because the heap holds the `k` largest values, its root `heap[0]` is always the `k`th largest element in the stream.

## Complexity
**Time**: O(n log k) init, O(log k) per `add`
- Each `add` performs at most one `heappush` and one `heappop` on a heap of size at most `k + 1`, taking O(log k) time.
- Initializing with `n` numbers runs this operation `n` times for O(n log k) total time.

```python
heappush(self.heap, val)        # O(log k)
if len(self.heap) > self.k:
    heappop(self.heap)          # O(log k)
```

**Space**: O(k)
- The min-heap never holds more than `k + 1` elements, keeping auxiliary space bounded by O(k).

```python
self.heap = []  # bounded to at most k elements after each operation
```

## Code
<details>
<summary>Brute Force</summary>

```python
class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = list(nums)

    def add(self, val: int) -> int:
        self.nums.append(val)
        # Re-sort all seen elements to locate the kth largest
        self.nums.sort()
        return self.nums[-self.k]

# Time:  O(n) init, O(m log m) per add — sorts all m elements seen so far on each add
# Space: O(m) — stores every element from the stream
```

</details>

<details>
<summary>Optimized: Min-Heap of Size k</summary>

```python
from heapq import heappop, heappush


class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = []
        # Stream initial values through the size-k min-heap
        for val in nums:
            heappush(self.heap, val)
            if len(self.heap) > k:
                heappop(self.heap)

    def add(self, val: int) -> int:
        heappush(self.heap, val)
        # Evict the smallest value if more than k elements are stored
        if len(self.heap) > self.k:
            heappop(self.heap)
        return self.heap[0]

# Time:  O(n log k) init, O(log k) per add — heap size stays bounded by k
# Space: O(k) — stores only the k largest elements
```

</details>
