# Solution: Maximum Product Subarray

## Baseline
- Because multiplying by a negative number flips signs, the smallest (most negative) product ending at the previous index can become the largest product at the current index.
- Maintain both `high` and `low`, the maximum and minimum products of any nonempty subarray ending at the current position, initialized to `nums[0]`.
- For each subsequent element `value`, compute `value * low` and `value * high` using the previous step's extremes.
- Update `low = min(value, from_low, from_high)` and `high = max(value, from_low, from_high)`, which naturally handles positive numbers, negative numbers, and resets on zero.
- Track the overall maximum `best = max(best, high)` across all indices and return `best`.

## Complexity
**Time**: O(n)
- The loop visits each element of `nums` once from index `1` to `n - 1`.
- Each iteration performs a constant number of multiplications and min/max comparisons.

```python
for index in range(1, len(nums)):            # O(n) iterations
    value = nums[index]
    from_low, from_high = value * low, value * high
    low = min(value, from_low, from_high)    # O(1) per element
    high = max(value, from_low, from_high)
    best = max(best, high)
```

**Space**: O(1)
- Only a fixed set of scalar variables (`low`, `high`, `best`) is maintained without slicing or extra arrays.

```python
low = high = best = nums[0]  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        best = nums[0]

        # Try every starting index and maintain the running product to each end index
        for start in range(n):
            product = 1
            for end in range(start, n):
                product *= nums[end]
                best = max(best, product)

        return best

# Time:  O(n²) — evaluates all n(n + 1) / 2 contiguous subarrays
# Space: O(1)  — only scalar product and best variables are stored
```

</details>

<details>
<summary>Optimized: Track Running Min and Max</summary>

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # low and high track min/max product of subarrays ending at the current index
        low = high = best = nums[0]

        for index in range(1, len(nums)):
            value = nums[index]
            # Compute both products before overwriting low and high
            from_low, from_high = value * low, value * high
            low = min(value, from_low, from_high)
            high = max(value, from_low, from_high)
            best = max(best, high)

        return best

# Time:  O(n) — single linear pass over nums
# Space: O(1) — only constant scalar variables are maintained
```

</details>
