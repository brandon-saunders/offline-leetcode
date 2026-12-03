# Solution: Find the Duplicate Number

## Baseline
- Treat `nums` as an implicit linked list where each index `i` points to `nums[i]`; because `n + 1` indices map into `1..n`, the walk from index `0` must enter a cycle whose entrance is the duplicate value.
- Run Phase 1 of Floyd's cycle detection from index `0`, advancing `slow = nums[slow]` and `fast = nums[nums[fast]]` until `slow == fast`.
- Start an `entrance` pointer at `0` while keeping `slow` at the meeting point.
- Advance both `entrance` and `slow` one step at a time until they meet; that common index is the duplicate number.
- Return `entrance` without modifying the input array.

## Complexity
**Time**: O(n)
- Phase 1 takes at most `n` steps for `fast` to catch `slow` inside the cycle.
- Phase 2 takes at most `n` steps for `entrance` and `slow` to meet at the cycle entrance.
- Each step performs O(1) array lookups, giving O(n) total time.

```python
while True:                       # Phase 1: O(n)
    slow = nums[slow]
    fast = nums[nums[fast]]
    if slow == fast:
        break

entrance = 0
while entrance != slow:           # Phase 2: O(n)
    entrance = nums[entrance]
    slow = nums[slow]
```

**Space**: O(1)
- Only three integer variables (`slow`, `fast`, `entrance`) are stored, and `nums` is never modified.

```python
slow = fast = 0  # O(1) auxiliary variables
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        seen = set()

        # Return the first number already recorded in the set
        for num in nums:
            if num in seen:
                return num
            seen.add(num)

        return -1

# Time:  O(n) — single pass with O(1) average hash set lookups
# Space: O(n) — stores up to n distinct elements in the set
```

</details>

<details>
<summary>Optimized: Binary Search on Value Range</summary>

```python
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        low, high = 1, len(nums) - 1

        # Binary search for the smallest value m where count(x <= m) > m
        while low < high:
            mid = (low + high) // 2
            count = sum(1 for num in nums if num <= mid)
            if count > mid:
                high = mid
            else:
                low = mid + 1

        return low

# Time:  O(n log n) — O(log n) binary search steps, each scanning all n elements
# Space: O(1) — only constant scalar variables are used without modifying nums
```

</details>

<details>
<summary>Optimized: Floyd's Cycle Detection</summary>

```python
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        # Phase 1: find a meeting point inside the cycle
        slow = fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        # Phase 2: find the cycle entrance, which is the duplicated value
        entrance = 0
        while entrance != slow:
            entrance = nums[entrance]
            slow = nums[slow]

        return entrance

# Time:  O(n) — both pointer phases traverse at most O(n) indices
# Space: O(1) — uses only three integer pointers without modifying nums
```

</details>
