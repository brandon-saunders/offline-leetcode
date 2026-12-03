# Solution: Reverse Integer

## Baseline
- Convert positive inputs to negative so the asymmetric 32-bit minimum (`-2³¹`) never overflows when negated.
- Extract decimal digits from right to left using modulo and truncation toward zero, building a nonpositive reversed accumulator.
- Before multiplying the accumulator by 10 and appending the next digit, check whether it would exceed `-2³¹` (or `-2³¹ + 1` for positive inputs).
- Return `0` immediately if the precheck detects a 32-bit signed overflow.
- Restore the original sign after all digits are processed.

## Complexity
**Time**: O(log₁₀ |x|)
- Each iteration removes one decimal digit from `x`, running once per digit in `x`.
- Because `x` is a 32-bit signed integer, it has at most 10 digits, making this O(1) in fixed-width terms.

```python
while x:                   # O(log₁₀ |x|) iterations (at most 10 for 32-bit ints)
    digit = x % 10
    if digit:
        digit -= 10
    x = (x - digit) // 10
```

**Space**: O(1)
- Only a fixed number of scalar variables (`negative`, `last_allowed`, `result`, `digit`) are maintained.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        # Convert magnitude to string, reverse characters, and parse back to int
        reversed_val = sign * int(str(abs(x))[::-1])

        # Enforce 32-bit signed integer bounds
        if reversed_val < -(2**31) or reversed_val > 2**31 - 1:
            return 0
        return reversed_val

# Time:  O(log₁₀ |x|) — string conversion and reversal touch each decimal digit once
# Space: O(log₁₀ |x|) — allocates a string for the digits of x
```

</details>

<details>
<summary>Optimized: Digit-by-Digit with Overflow Precheck</summary>

```python
class Solution:
    def reverse(self, x: int) -> int:
        negative = x < 0
        # Work in negative space so -2^31 never overflows when taking magnitude
        if x > 0:
            x = -x

        # Signed 32-bit limits in negative space: -2147483648 (neg) and -2147483647 (pos)
        last_allowed = -8 if negative else -7
        result = 0

        while x:
            # Extract nonpositive last digit and truncate x toward zero
            digit = x % 10
            if digit:
                digit -= 10
            x = (x - digit) // 10

            # Precheck before result * 10 + digit to avoid 32-bit overflow
            if result < -214748364:
                return 0
            if result == -214748364 and digit < last_allowed:
                return 0

            result = result * 10 + digit

        return result if negative else -result

# Time:  O(log₁₀ |x|) — processes one decimal digit per iteration (at most 10 for 32-bit ints)
# Space: O(1)         — uses only constant integer state
```

</details>
