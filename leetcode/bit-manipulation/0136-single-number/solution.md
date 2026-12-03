# Solution: Single Number

## Baseline
- Initialize a running accumulator `unpaired = 0` and XOR it with every element in `nums`.
- Because XOR is commutative and associative, identical pairs cancel out (`x ^ x = 0`) regardless of their positions.
- XORing the remaining unique number with `0` leaves it unchanged (`x ^ 0 = x`), so the final accumulator is the answer.

## Complexity
**Time**: O(n)
- Performs a single pass over all `n` elements of `nums` with O(1) bitwise XOR work per element.

```python
unpaired = 0
for value in nums:    # O(n) single pass
    unpaired ^= value
```

**Space**: O(1)
- Uses only a single integer accumulator regardless of input size.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        # Check each element's frequency by scanning the entire list
        for i, value in enumerate(nums):
            count = 0
            for j, other in enumerate(nums):
                if value == other:
                    count += 1
            if count == 1:
                return value
        return 0

# Time:  O(n²) — compares every element against all n elements
# Space: O(1)  — uses only constant counters
```

</details>

<details>
<summary>Optimized: Hash Set</summary>

```python
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen = set()
        # Add unseen numbers and remove them when their pair appears
        for value in nums:
            if value in seen:
                seen.remove(value)
            else:
                seen.add(value)
        return seen.pop()

# Time:  O(n) — single pass with O(1) average hash set insertions and deletions
# Space: O(n) — stores up to (n + 1) / 2 elements in the set
```

</details>

<details>
<summary>Optimized: Bitwise XOR</summary>

```python
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        unpaired = 0
        # Equal pairs cancel via x ^ x = 0, leaving only the single number
        for value in nums:
            unpaired ^= value
        return unpaired

# Time:  O(n) — single pass over nums
# Space: O(1) — single integer accumulator
```

</details>
