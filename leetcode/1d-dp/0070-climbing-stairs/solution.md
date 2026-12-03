# Solution: Climbing Stairs

## Baseline
- Any sequence reaching step `k` ends with either a 1-step move from `k - 1` or a 2-step move from `k - 2`.
- Therefore the number of ways follows the Fibonacci recurrence `ways[k] = ways[k - 1] + ways[k - 2]` with base cases `ways[0] = 1` and `ways[1] = 1`.
- Because each step depends only on the previous two counts, maintain two rolling variables instead of a full DP array.
- Iterate from step `2` through `n`, shifting `(older, newer)` to `(newer, older + newer)` each time.
- Return `newer` once the loop reaches step `n`.

## Complexity
**Time**: O(n)
- The loop runs `n - 1` iterations from `2` to `n`.
- Each iteration performs a single O(1) addition and variable swap.

```python
for _ in range(2, n + 1):           # O(n) iterations
    older, newer = newer, older + newer  # O(1) work per step
```

**Space**: O(1)
- Only two integer variables (`older` and `newer`) are stored regardless of `n`.

```python
older, newer = 1, 1  # O(1) rolling state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        # Base cases: 1 way to stay at step 0 or reach step 1
        if n <= 1:
            return 1
        # Sum ways from 1 step below and 2 steps below
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)

# Time:  O(2^n) — each call branches into two recursive calls without caching
# Space: O(n)   — maximum recursion stack depth is n
```

</details>

<details>
<summary>Optimized: Dynamic Programming (Tabulation)</summary>

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        # dp[k] = number of distinct ways to reach step k
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1

        for step in range(2, n + 1):
            dp[step] = dp[step - 1] + dp[step - 2]

        return dp[n]

# Time:  O(n) — computes each step from 2 to n once in O(1)
# Space: O(n) — stores the DP table of size n + 1
```

</details>

<details>
<summary>Optimized: Space-Optimized DP</summary>

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        # older = ways[k - 2], newer = ways[k - 1]
        older, newer = 1, 1

        for _ in range(2, n + 1):
            older, newer = newer, older + newer

        return newer

# Time:  O(n) — single pass from step 2 to n
# Space: O(1) — only two rolling integer variables are stored
```

</details>

## Bonus
### Matrix Exponentiation
- Express the Fibonacci recurrence as a 2 × 2 matrix transformation where raising `[[1, 1], [1, 0]]` to the `n`th power places `ways[n]` at entry `[0][0]`.
- Compute the matrix power via binary exponentiation by repeatedly squaring the base matrix and multiplying into the identity matrix whenever the current bit of `n` is set.
- Each 2 × 2 matrix multiplication takes constant time, reducing the step count from linear to logarithmic in `n`.

**Time**: O(log n) — binary exponentiation of a 2 × 2 matrix
**Space**: O(1) — fixed-size 2 × 2 matrices

<details>
<summary>Matrix Exponentiation</summary>

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        def multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
            return [
                [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
                [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]],
            ]

        # [[1, 1], [1, 0]]^n has ways[n] at position [0][0]
        result = [[1, 0], [0, 1]]  # 2x2 identity matrix
        base = [[1, 1], [1, 0]]
        exp = n

        while exp > 0:
            if exp & 1:
                result = multiply(result, base)
            base = multiply(base, base)
            exp >>= 1

        return result[0][0]

# Time:  O(log n) — binary exponentiation of a 2 × 2 matrix
# Space: O(1)     — fixed-size 2 × 2 matrices
```

</details>
