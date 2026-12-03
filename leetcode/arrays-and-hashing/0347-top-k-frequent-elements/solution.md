# Solution: Top K Frequent Elements

## Baseline
- Count the frequency of every element in `nums` using a hash map.
- Create `len(nums) + 1` buckets where `buckets[f]` holds all elements that appear exactly `f` times.
- Place each distinct element into the bucket corresponding to its frequency.
- Walk the buckets from highest frequency (`len(nums)`) down to `1`, collecting elements until `k` have been gathered.

## Complexity
**Time**: O(n)
- Counting frequencies takes one linear pass over `nums`.
- Distributing distinct elements into buckets and scanning the `n + 1` buckets from high to low each visit at most `n` elements and `n + 1` buckets.

```python
buckets = [[] for _ in range(len(nums) + 1)]  # O(n)
for num, freq in counts.items():              # O(n)
    buckets[freq].append(num)
for freq in range(len(nums), 0, -1):          # O(n) total across all buckets
    for num in buckets[freq]:
        result.append(num)
        if len(result) == k:
            return result
```

**Space**: O(n)
- The frequency map stores up to `n` entries and the bucket array has `n + 1` slots holding at most `n` distinct elements total.

```python
counts = Counter(nums)                        # O(n)
buckets = [[] for _ in range(len(nums) + 1)]  # O(n)
```

## Code
<details>
<summary>Brute Force</summary>

```python
from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        # Sort all distinct elements by descending frequency and take the first k
        ordered = sorted(counts.keys(), key=lambda x: counts[x], reverse=True)
        return ordered[:k]

# Time:  O(n log n) — sorting up to n distinct elements by frequency
# Space: O(n)       — storing the frequency map and sorted key list
```

</details>

<details>
<summary>Optimized: Min-Heap of Size K</summary>

```python
from collections import Counter
import heapq


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        # Keep a min-heap of size at most k so the smallest frequency is evicted first
        heap = []
        for num, freq in counts.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [num for _, num in heap]

# Time:  O(n log k) — up to n heap pushes/pops on a heap of size k
# Space: O(n)       — frequency map of size up to n plus heap of size k
```

</details>

<details>
<summary>Optimized: Bucket Sort</summary>

```python
from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        # Index buckets by frequency (1..len(nums))
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in counts.items():
            buckets[freq].append(num)

        # Collect elements from highest frequency downward until k are found
        result = []
        for freq in range(len(nums), 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result
        return result

# Time:  O(n) — linear counting, bucketing, and descending scan
# Space: O(n) — frequency map and n + 1 frequency buckets
```

</details>
