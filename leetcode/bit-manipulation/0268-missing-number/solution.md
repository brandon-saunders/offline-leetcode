# Solution: Missing Number

## Baseline
- Initialize an accumulator `missing` with `len(nums)` to cover the upper endpoint `n` of the range `[0, n]`.
- Iterate through each `(index, value)` pair in `nums` and XOR both `index` and `value` into `missing`.
- Every present number appears once as an index (or the initial `n`) and once in `nums`, so all present values cancel out via `x ^ x == 0`.
- Return `missing`, which holds the sole absent value.

## Complexity
**Time**: O(n)
- A single pass over `nums` performs two constant-time XOR operations per element.

```python
missing = len(nums)
for index, value in enumerate(nums):  # O(n) single pass
    missing ^= index
    missing ^= value
```

**Space**: O(1)
- Only a single integer accumulator `missing` is used in addition to the loop variables.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # Check every candidate in [0, n] with a linear membership search
        for candidate in range(len(nums) + 1):
            if candidate not in nums:
                return candidate
        return -1

# Time:  O(n²) — up to n + 1 linear scans over nums
# Space: O(1)  — no extra data structures allocated
```

</details>

<details>
<summary>Optimized: Hash Set</summary>

```python
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        present = set(nums)
        # Check each value in [0, n] in O(1) average time
        for candidate in range(len(nums) + 1):
            if candidate not in present:
                return candidate
        return -1

# Time:  O(n) — builds the set in O(n) and checks up to n + 1 candidates in O(1) each
# Space: O(n) — stores all n numbers in a hash set
```

</details>

<details>
<summary>Optimized: Bitwise XOR</summary>

```python
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # Start with n so the full range [0, n] is XORed against all array entries
        missing = len(nums)
        for index, value in enumerate(nums):
            missing ^= index
            missing ^= value
        return missing

# Time:  O(n) — single linear pass over nums
# Space: O(1) — only a single integer accumulator is stored
```

</details>
