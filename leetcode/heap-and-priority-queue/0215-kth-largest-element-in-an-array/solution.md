# Solution: Kth Largest Element in an Array

## Baseline
- Maintain a min-heap of size at most `k` holding the `k` largest elements seen so far.
- Iterate through `nums`, pushing each value onto the min-heap.
- Whenever the heap size exceeds `k`, pop the smallest element so only the `k` largest remain.
- After processing all elements, the root of the min-heap is the `k`th largest element.

## Complexity
**Time**: O(n log k)
- Each of the `n` elements is pushed onto the heap and at most popped once.
- Each heap operation on a heap of size at most `k + 1` takes O(log k) time, giving O(n log k) total.

```python
for value in nums:           # O(n) elements
    heappush(largest, value) # O(log k)
    if len(largest) > k:
        heappop(largest)     # O(log k)
```

**Space**: O(k)
- The min-heap stores at most `k + 1` elements at any time.

```python
largest = []  # bounded to k + 1 elements -> O(k) space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # Sort the array in ascending order and pick the kth element from the end
        return sorted(nums)[-k]

# Time:  O(n log n) — sorting the entire array
# Space: O(n)       — sorted() creates a new list of length n
```

</details>

<details>
<summary>Optimized: Min-Heap of Size k</summary>

```python
from heapq import heappush, heappop

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        largest = []

        for value in nums:
            heappush(largest, value)
            # Evict the smallest candidate once we hold more than k elements
            if len(largest) > k:
                heappop(largest)

        # Root of the min-heap is the smallest of the k largest values
        return largest[0]

# Time:  O(n log k) — n pushes and at most n - k pops on a heap of size O(k)
# Space: O(k)       — heap holds at most k + 1 elements
```

</details>

## Bonus
### Quickselect (3-Way Partition)
- Convert the `k`th largest query into finding index `target = len(nums) - k` in ascending sorted order without fully sorting the array.
- Repeatedly pick a random pivot and apply Dutch National Flag 3-way partitioning (`< pivot`, `== pivot`, `> pivot`) so duplicates are grouped together in one pass.
- Discard the side that cannot contain `target` and return `nums[target]` as soon as `target` falls inside the equal-to-pivot range.

**Time**: O(n) average, O(n²) worst — random pivot halves the search range on average
**Space**: O(1) — partitions nums in place iteratively

<details>
<summary>Quickselect (3-Way Partition)</summary>

```python
import random

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        target = len(nums) - k  # index in sorted ascending order
        left, right = 0, len(nums) - 1

        while left <= right:
            pivot = nums[random.randint(left, right)]
            # Dutch National Flag 3-way partition handles duplicate values efficiently
            lt, i, gt = left, left, right
            while i <= gt:
                if nums[i] < pivot:
                    nums[lt], nums[i] = nums[i], nums[lt]
                    lt += 1
                    i += 1
                elif nums[i] > pivot:
                    nums[i], nums[gt] = nums[gt], nums[i]
                    gt -= 1
                else:
                    i += 1

            # Narrow search to the partition containing target
            if target < lt:
                right = lt - 1
            elif target > gt:
                left = gt + 1
            else:
                return nums[target]

        return -1

# Time:  O(n) average, O(n²) worst — random pivot halves the search range on average
# Space: O(1)                      — partitions nums in place iteratively
```

</details>
