# Solution: Number of 1 Bits

## Baseline
- Use Brian Kernighan's trick: `n & (n - 1)` always clears the least significant set bit of `n`.
- Repeat `n &= n - 1` and increment `count` while `n` is nonzero, skipping over all zero bits directly.
- Return `count` once `n` reaches zero.

## Complexity
**Time**: O(k)
- Runs exactly once per set bit `k` in `n` (at most 32 iterations for a 32-bit integer, or O(1) in fixed-width terms).

```python
while n:            # O(k) iterations, where k is the number of 1 bits
    n &= n - 1      # Clears the lowest set bit in O(1)
    count += 1
```

**Space**: O(1)
- Only a single integer counter (`count`) is stored.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        # Inspect every bit position from least significant upward
        while n:
            count += n & 1
            n >>= 1
        return count

# Time:  O(log n) — checks every bit up to the highest set bit (at most 32, O(1) for 32-bit ints)
# Space: O(1)     — single integer counter
```

</details>

<details>
<summary>Optimized: Brian Kernighan's Algorithm</summary>

```python
class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        # Each iteration strips the lowest set bit directly
        while n:
            n &= n - 1
            count += 1
        return count

# Time:  O(k) — iterates once per set bit k (at most 32, O(1) for 32-bit ints)
# Space: O(1) — single integer counter
```

</details>
