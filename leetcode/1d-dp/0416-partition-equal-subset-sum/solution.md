# Solution: Partition Equal Subset Sum

## Baseline
- If `sum(nums)` is odd, return `False` immediately; otherwise reduce the problem to finding a subset that sums to `target = total // 2`.
- Maintain a 1D boolean array `dp` where `dp[s]` indicates whether some subset of processed elements sums to `s`, initialized with `dp[0] = True`.
- For each `num` in `nums`, iterate `s` backwards from `target` down to `num` and set `dp[s] = dp[s] or dp[s - num]`.
- Iterating backwards ensures each element is used at most once (0/1 knapsack) instead of being reused multiple times in the same pass.
- Return `dp[target]` once all elements are processed.

## Complexity
**Time**: O(n · target)
- Let `n = len(nums)` and `target = sum(nums) // 2`.
- For each of the `n` numbers, the inner loop visits up to `target` sums in O(1) work per step.
- This gives O(n · target) total time.

```python
for num in nums:                              # O(n) elements
    for s in range(target, num - 1, -1):      # up to O(target) sums
        if dp[s - num]:
            dp[s] = True
```

**Space**: O(target)
- Reusing a single 1D boolean array `dp` of size `target + 1` takes O(target) auxiliary space.

```python
dp = [False] * (target + 1)  # O(target) space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2

        def dfs(idx: int, rem: int) -> bool:
            if rem == 0:
                return True
            if idx == len(nums) or rem < 0:
                return False
            # Try either including or skipping nums[idx]
            return dfs(idx + 1, rem - nums[idx]) or dfs(idx + 1, rem)

        return dfs(0, target)

# Time:  O(2^n) — explores up to two choices (take or skip) for each of n elements
# Space: O(n)   — recursion stack depth up to n
```

</details>

<details>
<summary>Optimized: Dynamic Programming</summary>

```python
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2

        # dp[s] is True if a subset of processed elements sums to s
        dp = [False] * (target + 1)
        dp[0] = True

        for num in nums:
            # Traverse backwards so each element is only used once
            for s in range(target, num - 1, -1):
                if dp[s - num]:
                    dp[s] = True
            if dp[target]:
                return True

        return dp[target]

# Time:  O(n · target) — n elements, each updating up to target subset sums
# Space: O(target)     — 1D boolean DP array of length target + 1
```

</details>

## Bonus
### Bitset DP
- Encode the entire boolean DP table in a single arbitrary-precision integer `reachable` where bit `s` is `1` if subset sum `s` is achievable, initialized to `1` (sum `0`).
- For each `num` in `nums`, update `reachable |= reachable << num` to add `num` to all currently reachable sums in parallel at word-level speed.
- After processing all elements, check whether bit `target` is set via `(reachable >> target) & 1`.

**Time**: O(n · target / w) — word-level bitshifts over an integer of up to 2·target bits (word size w)
**Space**: O(target / w) — stores a single bitmask integer representing reachable sums

<details>
<summary>Bitset DP</summary>

```python
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2

        # Bit s of reachable is 1 iff subset sum s is achievable; start with sum 0
        reachable = 1
        for num in nums:
            # Shift all reachable sums by num and merge via bitwise OR
            reachable |= reachable << num

        return bool((reachable >> target) & 1)

# Time:  O(n · target / w) — word-level bitshifts over an integer of up to 2·target bits (word size w)
# Space: O(target / w)     — stores a single bitmask integer representing reachable sums
```

</details>
