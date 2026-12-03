# Solution: Reverse Bits

## Baseline
- Initialize `reversed_value = 0` and loop exactly 32 times so leading zeros in the 32-bit input become trailing zeros in the output.
- In each iteration, shift `reversed_value` left by 1 and OR it with the least significant bit of `n` (`n & 1`).
- Shift `n` right by 1 to expose the next bit for the following iteration.
- Return `reversed_value` after all 32 bits have been processed.

## Complexity
**Time**: O(1)
- Always executes a fixed 32 iterations with O(1) bitwise operations per step.

```python
for _ in range(32):                                # Fixed 32 iterations
    reversed_value = (reversed_value << 1) | (n & 1)
    n >>= 1
```

**Space**: O(1)
- Only a single integer accumulator (`reversed_value`) is maintained.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def reverseBits(self, n: int) -> int:
        # Format as a zero-padded 32-bit binary string, reverse it, and parse base 2
        return int(f"{n:032b}"[::-1], 2)

# Time:  O(1) — formats, reverses, and parses a fixed 32-character string
# Space: O(1) — allocates a fixed 32-character string
```

</details>

<details>
<summary>Optimized: Bit-by-Bit Shifting</summary>

```python
class Solution:
    def reverseBits(self, n: int) -> int:
        reversed_value = 0
        # Process all 32 bit positions, including leading zeros
        for _ in range(32):
            reversed_value = (reversed_value << 1) | (n & 1)
            n >>= 1
        return reversed_value

# Time:  O(1) — fixed 32 iterations of bitwise operations
# Space: O(1) — single integer accumulator
```

</details>

## Bonus
### Divide and Conquer Bit Swap
- Reverse all 32 bits in parallel using a butterfly swap network that recursively swaps halves of shrinking block sizes: 16, 8, 4, 2, and 1 bit.
- Each stage applies complementary bitmasks to isolate left and right blocks, shifts them into each other's positions, and combines them with bitwise OR.
- Completes in `log₂(32) = 5` branchless steps with zero loops.

**Time**: O(1) — completes in 5 constant-time parallel bit-swap steps (O(log w))
**Space**: O(1) — in-place bitmask operations on n

<details>
<summary>Divide and Conquer Bit Swap</summary>

```python
class Solution:
    def reverseBits(self, n: int) -> int:
        # Swap 16-bit halves, then 8-bit bytes, 4-bit nibbles, 2-bit pairs, and 1-bit adjacents
        n = ((n & 0xFFFF0000) >> 16) | ((n & 0x0000FFFF) << 16)
        n = ((n & 0xFF00FF00) >> 8) | ((n & 0x00FF00FF) << 8)
        n = ((n & 0xF0F0F0F0) >> 4) | ((n & 0x0F0F0F0F) << 4)
        n = ((n & 0xCCCCCCCC) >> 2) | ((n & 0x33333333) << 2)
        n = ((n & 0xAAAAAAAA) >> 1) | ((n & 0x55555555) << 1)
        return n

# Time:  O(1) — completes in 5 constant-time parallel bit-swap steps (O(log w))
# Space: O(1) — in-place bitmask operations on n
```

</details>
