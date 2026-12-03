# Solution: Jump Game

## Baseline
- Maintain `farthest`, the maximum index reachable from all indices scanned so far, starting at `0`.
- Iterate through `nums` from left to right with index `i` and jump length `distance`.
- If `i > farthest`, index `i` is unreachable across a gap, so return `False` immediately.
- Otherwise update `farthest = max(farthest, i + distance)` to extend the reachable prefix.
- If the loop completes without hitting an unreachable index, return `True`.

## Complexity
**Time**: O(n)
- Each element of `nums` is inspected at most once with O(1) comparison and update work.

```python
for i, distance in enumerate(nums):     # at most n iterations
    if i > farthest:
        return False
    farthest = max(farthest, i + distance)
```

**Space**: O(1)
- Only a single integer `farthest` is stored during the traversal.

```python
farthest = 0  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)

        def dfs(i: int) -> bool:
            if i >= n - 1:
                return True
            # Try every possible jump length from index i
            for nxt in range(i + 1, min(n, i + nums[i] + 1)):
                if dfs(nxt):
                    return True
            return False

        return dfs(0)

# Time:  O(2^n) — explores up to 2^(n-1) jump sequences in the worst case
# Space: O(n)   — recursion stack depth up to n
```

</details>

<details>
<summary>Optimized: Dynamic Programming</summary>

```python
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        # reachable[i] is True if index i can be reached from index 0
        reachable = [False] * n
        reachable[0] = True

        for i in range(n):
            if not reachable[i]:
                continue
            farthest = min(n - 1, i + nums[i])
            for nxt in range(i + 1, farthest + 1):
                reachable[nxt] = True

        return reachable[-1]

# Time:  O(n²) — each reachable index marks up to O(n) future indices
# Space: O(n)  — stores the reachable boolean array of length n
```

</details>

<details>
<summary>Optimized: Greedy</summary>

```python
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        farthest = 0

        for i, distance in enumerate(nums):
            # Current index lies past the farthest reachable position
            if i > farthest:
                return False
            farthest = max(farthest, i + distance)

        return True

# Time:  O(n) — single linear scan over nums
# Space: O(1) — only tracks farthest
```

</details>
