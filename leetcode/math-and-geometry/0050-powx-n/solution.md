# Solution: Pow(x, n)

## Baseline
- If `n` is negative, invert the base (`base = 1.0 / x`) and negate the exponent (`power = -n`) so we always work with a nonnegative integer exponent.
- Use binary exponentiation (exponentiation by squaring) with an accumulator `answer = 1.0`.
- While `power > 0`, multiply `answer` by `base` whenever `power` is odd, then halve `power` and square `base`.
- Return `answer` once `power` reaches zero.

## Complexity
**Time**: O(log |n|)
- Each iteration halves `power` via integer division (`power //= 2`), so the loop runs at most `⌊log₂(|n|)⌋ + 1` times.
- Every iteration performs a constant number of floating-point multiplications and integer operations.

```python
while power:              # Runs O(log |n|) iterations as power halves each step
    if power % 2:
        answer *= base
    power //= 2
    if power:
        base *= base
```

**Space**: O(1)
- Only a fixed set of scalar variables (`base`, `power`, `answer`) is maintained throughout the loop.

```python
base, power = (1.0 / x, -n) if n < 0 else (x, n)
answer = 1.0              # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
        base, power = (1.0 / x, -n) if n < 0 else (x, n)
        answer = 1.0

        # Multiply by base once for each unit of the exponent
        for _ in range(power):
            answer *= base

        return answer

# Time:  O(|n|) — performs |n| multiplications (TLE for large |n|)
# Space: O(1)   — uses only constant scalar variables
```

</details>

<details>
<summary>Optimized: Recursive Binary Exponentiation</summary>

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
        def fast_pow(base: float, power: int) -> float:
            if power == 0:
                return 1.0
            half = fast_pow(base, power // 2)
            # Square the half result, multiplying by base once more if power is odd
            return half * half if power % 2 == 0 else half * half * base

        if n < 0:
            return fast_pow(1.0 / x, -n)
        return fast_pow(x, n)

# Time:  O(log |n|) — halves the exponent on each recursive call
# Space: O(log |n|) — recursion call stack depth is O(log |n|)
```

</details>

<details>
<summary>Optimized: Iterative Binary Exponentiation</summary>

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
        # Handle negative exponents by inverting the base
        base, power = (1.0 / x, -n) if n < 0 else (x, n)
        answer = 1.0

        # Process the binary representation of power from least significant bit upward
        while power:
            if power % 2:
                answer *= base
            power //= 2
            if power:
                base *= base

        return answer

# Time:  O(log |n|) — exponent is halved on every iteration
# Space: O(1)       — iterative loop uses only constant auxiliary variables
```

</details>
