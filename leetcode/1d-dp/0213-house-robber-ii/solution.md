# Solution: House Robber II

## Baseline
- Because the first and last houses are adjacent in a circle, no valid selection can rob both of them.
- If there is only one house, return `nums[0]` directly.
- Otherwise, split the circle into two straight-line House Robber subproblems: `[0, n - 1)` (excluding the last house) and `[1, n)` (excluding the first house).
- Solve each linear range with two rolling DP variables (`two_back` and `previous`) using index bounds to avoid slicing copies.
- Return the maximum of the two results.

## Complexity
**Time**: O(n)
- Each call to `path_best` scans `n - 1` houses once with O(1) work per house.
- Running `path_best` twice takes `2(n - 1)` steps, which is O(n) total time.

```python
def path_best(start: int, stop: int) -> int:
    two_back, previous = 0, 0
    for index in range(start, stop):                       # O(n) pass
        current = max(previous, two_back + nums[index])    # O(1) update
        two_back, previous = previous, current
    return previous
```

**Space**: O(1)
- Passing `start` and `stop` indices avoids creating sliced subarrays, leaving only constant scalar variables.

```python
two_back, previous = 0, 0  # O(1) rolling state, no array slicing
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def dfs(i: int, stop: int) -> int:
            if i >= stop:
                return 0
            # Either skip house i or rob it and jump to i + 2
            return max(dfs(i + 1, stop), nums[i] + dfs(i + 2, stop))

        # Exclude either the last house or the first house to break the circle
        return max(dfs(0, len(nums) - 1), dfs(1, len(nums)))

# Time:  O(2^n) — two exponential recursive searches without memoization
# Space: O(n)   — maximum recursion stack depth is n
```

</details>

<details>
<summary>Optimized: Two-Pass Linear DP</summary>

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        # Handle single-house edge case before excluding endpoints
        if len(nums) == 1:
            return nums[0]

        def path_best(start: int, stop: int) -> int:
            # Standard space-optimized House Robber on nums[start:stop]
            two_back, previous = 0, 0
            for index in range(start, stop):
                current = max(previous, two_back + nums[index])
                two_back, previous = previous, current
            return previous

        # Best of excluding the last house vs. excluding the first house
        return max(path_best(0, len(nums) - 1), path_best(1, len(nums)))

# Time:  O(n) — two linear passes over n - 1 elements
# Space: O(1) — uses index bounds and rolling variables with no array slicing
```

</details>
