# Solution: Counting Bits

## Baseline
- Removing the least significant bit of `i` yields `i >> 1`, whose set-bit count has already been computed.
- Initialize an array `counts` of length `n + 1` with `counts[0] = 0`.
- Iterate `value` from `1` to `n` and compute `counts[value] = counts[value >> 1] + (value & 1)`.
- Return `counts` once all values up to `n` are filled.

## Complexity
**Time**: O(n)
- The loop runs `n` times and computes each entry in O(1) time using a table lookup and bitwise operations.

```python
counts = [0] * (n + 1)
for value in range(1, n + 1):                      # O(n) iterations
    counts[value] = counts[value >> 1] + (value & 1)  # O(1) transition
```

**Space**: O(1)
- Only the loop index is used as auxiliary space beyond the required O(n) output array `counts`.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def countBits(self, n: int) -> list[int]:
        counts = []

        # Count set bits independently for every integer from 0 to n
        for value in range(n + 1):
            bits = 0
            x = value
            while x:
                x &= x - 1  # Clear the lowest set bit
                bits += 1
            counts.append(bits)

        return counts

# Time:  O(n log n) — each of the n + 1 numbers has up to O(log n) set bits
# Space: O(1)       — constant auxiliary space (excluding the O(n) output list)
```

</details>

<details>
<summary>Optimized: Dynamic Programming (Bit Shift)</summary>

```python
class Solution:
    def countBits(self, n: int) -> list[int]:
        counts = [0] * (n + 1)

        # Reuse the count for value >> 1 and add the removed least significant bit
        for value in range(1, n + 1):
            counts[value] = counts[value >> 1] + (value & 1)

        return counts

# Time:  O(n) — fills each of the n entries in O(1) time
# Space: O(1) — constant auxiliary space (excluding the O(n) output list)
```

</details>
