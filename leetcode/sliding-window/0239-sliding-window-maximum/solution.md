# Solution: Sliding Window Maximum

## Baseline
- Maintain a monotonic decreasing deque of candidate indices whose values strictly decrease from front to back.
- At each index `right`, pop indices from the front of the deque if they have fallen out of the window (`<= right - k`).
- Pop indices from the back while their values are `<= nums[right]`, since `nums[right]` is both larger (or equal) and expires later.
- Append `right` to the deque, and once `right >= k - 1`, record `nums[deque[0]]` as the current window's maximum.

## Complexity
**Time**: O(n)
- Each index from `0` to `n - 1` is pushed onto the deque once and popped at most once (from either the front or the back).
- Total deque operations across the entire scan are bounded by `2n`, yielding O(n) amortized time.

```python
for right, value in enumerate(nums):               # n iterations
    while candidates and candidates[0] <= right - k:
        candidates.popleft()                       # each index popped at most once
    while candidates and nums[candidates[-1]] <= value:
        candidates.pop()                           # each index popped at most once
    candidates.append(right)                       # each index pushed once
```

**Space**: O(k)
- Expired indices outside the window of size `k` are removed at each step, so the deque holds at most `k` indices at any time.
- This counts auxiliary space only, excluding the O(n - k + 1) output array.

```python
candidates = deque()  # at most k indices in the current window -> O(k)
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        # Compute the maximum directly for every window of length k
        return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]

# Time:  O(n * k) — n - k + 1 windows, each taking O(k) to scan
# Space: O(k)     — slicing creates a temporary window of size k (excluding output)
```

</details>

<details>
<summary>Optimized: Max Heap (Lazy Deletion)</summary>

```python
import heapq


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        # Store (-value, index) to simulate a max heap in Python
        heap = []
        answer = []

        for right, value in enumerate(nums):
            heapq.heappush(heap, (-value, right))
            if right >= k - 1:
                # Lazily discard elements whose indices are outside the current window
                while heap[0][1] <= right - k:
                    heapq.heappop(heap)
                answer.append(-heap[0][0])

        return answer

# Time:  O(n log n) — each element is pushed once and popped at most once from a heap of size up to n
# Space: O(n)       — heap can retain up to n elements before lazy deletion (excluding output)
```

</details>

<details>
<summary>Optimized: Monotonic Deque</summary>

```python
from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        candidates = deque()  # Indices with strictly decreasing values in nums
        answer = []

        for right, value in enumerate(nums):
            # Remove indices that have slid past the left edge of the window
            while candidates and candidates[0] <= right - k:
                candidates.popleft()
            # Remove smaller or equal elements that can never be the maximum again
            while candidates and nums[candidates[-1]] <= value:
                candidates.pop()
            candidates.append(right)
            # Front of the deque holds the maximum once the first full window forms
            if right >= k - 1:
                answer.append(nums[candidates[0]])

        return answer

# Time:  O(n) — each index is appended and popped at most once
# Space: O(k) — deque stores at most k indices (excluding O(n - k + 1) output)
```

</details>
