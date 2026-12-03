# Solution: Sum of Two Integers

## Baseline
- Use bitwise XOR (`value ^ carry`) to compute the sum bits without carries, and `(value & carry) << 1` to compute the carries shifted into the next bit position.
- Mask operands and carries with `0xFFFFFFFF` so Python's arbitrary-precision integers behave as fixed 32-bit two's complement values.
- Repeat until `carry` becomes `0`, meaning no further carry propagation is needed.
- If the 32-bit sign bit (`0x80000000`) is set, decode the negative value with `~(value ^ mask)`; otherwise return `value`.

## Complexity
**Time**: O(1)
- Each carry shifts left by at least one bit position within a fixed 32-bit width, so the loop runs at most 32 times.

```python
while carry:                      # At most 32 iterations
    sources = value & carry
    value ^= carry
    carry = (sources << 1) & mask
```

**Space**: O(1)
- Only a fixed number of integer variables (`mask`, `value`, `carry`, `sources`) are stored.

## Code
<details>
<summary>Optimized: Bitwise Carry Propagation</summary>

```python
class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        value = a & mask
        carry = b & mask

        # Repeat carry-free addition and carry shifting until no carry remains
        while carry:
            sources = value & carry
            value ^= carry
            carry = (sources << 1) & mask

        # Convert 32-bit two's complement back to a signed Python integer if negative
        if value & 0x80000000:
            return ~(value ^ mask)
        return value

# Time:  O(1) — at most 32 iterations for 32-bit integers
# Space: O(1) — uses only constant integer variables
```

</details>
