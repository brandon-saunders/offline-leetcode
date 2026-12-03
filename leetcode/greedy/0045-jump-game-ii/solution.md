# Solution: Jump Game II

## Baseline
- Treat the indices reachable in `k` jumps as a contiguous BFS layer ending at `boundary`.
- Maintain `next_boundary`, the farthest index reachable from any position scanned in the current layer (`max(next_boundary, i + nums[i])`).
- Iterate `i` from `0` to `len(nums) - 2`, since reaching the last index never requires another jump.
- Whenever `i` reaches `boundary`, increment `jumps` and advance `boundary` to `next_boundary` to start the next layer.
- Return `jumps` once the loop finishes.

## Complexity
**Time**: O(n)
- The loop visits each index from `0` to `n - 2` once, performing O(1) work per step.

```python
for i in range(len(nums) - 1):                 # n - 1 iterations
    next_boundary = max(next_boundary, i + nums[i])
    if i == boundary:
        jumps += 1
        boundary = next_boundary
```

**Space**: O(1)
- Only three integer variables (`jumps`, `boundary`, `next_boundary`) are maintained throughout the scan.

```python
jumps = boundary = next_boundary = 0  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)

        def dfs(i: int) -> int:
            if i >= n - 1:
                return 0
            best = n
            # Try every reachable landing index from i
            for nxt in range(i + 1, min(n, i + nums[i] + 1)):
                best = min(best, 1 + dfs(nxt))
            return best

        return dfs(0)

# Time:  O(2^n) — explores up to 2^(n-1) jump sequences in the worst case
# Space: O(n)   — recursion stack depth up to n
```

</details>

<details>
<summary>Optimized: Dynamic Programming</summary>

```python
class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        # dp[i] = minimum jumps needed to reach index i
        dp = [n] * n
        dp[0] = 0

        for i in range(n):
            farthest = min(n - 1, i + nums[i])
            for nxt in range(i + 1, farthest + 1):
                dp[nxt] = min(dp[nxt], dp[i] + 1)

        return dp[-1]

# Time:  O(n²) — each index updates up to O(n) reachable future indices
# Space: O(n)  — stores the dp array of length n
```

</details>

<details>
<summary>Optimized: Greedy (BFS Layers)</summary>

```python
class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        boundary = 0
        next_boundary = 0

        # Stop before the last index since no jump is needed once there
        for i in range(len(nums) - 1):
            next_boundary = max(next_boundary, i + nums[i])
            # Reached the end of the current jump layer; commit to the next layer
            if i == boundary:
                jumps += 1
                boundary = next_boundary

        return jumps

# Time:  O(n) — single left-to-right pass over nums
# Space: O(1) — only tracks jumps, boundary, and next_boundary
```

</details>
