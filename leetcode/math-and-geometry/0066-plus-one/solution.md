# Solution: Plus One

## Baseline
- Scan `digits` from right to left (least significant digit first) to simulate elementary addition of `1`.
- If the current digit is less than `9`, increment it by `1` and return `digits` immediately since no further carry is produced.
- Otherwise, set the current digit to `0` and continue propagating the carry to the left.
- If the loop finishes (every digit was `9`), prepend `1` by returning `[1] + digits`.

## Complexity
**Time**: O(n)
- In the worst case (all digits are `9`), the loop scans all `n` digits and builds `[1] + digits` in O(n) time.
- When the last digit is less than `9`, the algorithm terminates in O(1) time.

```python
for index in range(len(digits) - 1, -1, -1):  # O(n) worst-case backward scan
    if digits[index] < 9:
        digits[index] += 1
        return digits
    digits[index] = 0
```

**Space**: O(1)
- Updating `digits` in place requires only a single loop index variable.
- Only the all-nines case allocates a new O(n) output list (`[1] + digits`).

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        # Convert the entire digit list into an integer, add 1, and convert back
        number = int("".join(str(d) for d in digits)) + 1
        return [int(ch) for ch in str(number)]

# Time:  O(n²) — arbitrary-precision decimal-to-binary-to-decimal conversion in Python (O(n) for fixed-width ints)
# Space: O(n)  — allocates intermediate strings and a new output list
```

</details>

<details>
<summary>Optimized: Right-to-Left Carry Propagation</summary>

```python
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        # Walk from least significant digit to most significant digit
        for index in range(len(digits) - 1, -1, -1):
            if digits[index] < 9:
                # First non-9 absorbs the carry; remaining prefix is unchanged
                digits[index] += 1
                return digits
            digits[index] = 0

        # All digits were 9, so add a new leading 1
        return [1] + digits

# Time:  O(n) — scans at most all n digits once (O(1) when last digit < 9)
# Space: O(1) — modifies digits in place (O(n) output allocation only when all digits are 9)
```

</details>
