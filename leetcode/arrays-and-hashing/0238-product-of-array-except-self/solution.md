# Solution: Product of Array Except Self

## Baseline
- The product of all elements except `nums[i]` equals the product of elements strictly to its left multiplied by the product of elements strictly to its right.
- Initialize the output array `answer` with `1`s and scan left to right with a running `left_product`.
- At each index `i`, store `left_product` in `answer[i]` before multiplying `left_product` by `nums[i]`.
- Scan right to left with a running `right_product`, multiplying `answer[i]` by `right_product` before updating `right_product` with `nums[i]`.
- Return `answer` without ever using division.

## Complexity
**Time**: O(n)
- The algorithm makes one forward pass and one backward pass over `nums`, doing O(1) arithmetic per element.
- Two linear passes yield O(n) total time.

```python
for i, value in enumerate(nums):        # O(n) forward pass for prefix products
    answer[i] = left_product
    left_product *= value

for i in range(len(nums) - 1, -1, -1):  # O(n) backward pass for suffix products
    answer[i] *= right_product
    right_product *= nums[i]
```

**Space**: O(1)
- Excluding the required `answer` output array, only two scalar accumulators (`left_product` and `right_product`) are stored.

```python
left_product = 1   # O(1) auxiliary state
right_product = 1  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [1] * n

        # Multiply all elements except index i for every position
        for i in range(n):
            product = 1
            for j in range(n):
                if i != j:
                    product *= nums[j]
            answer[i] = product

        return answer

# Time:  O(n²) — for each of the n indices, multiplies the other n - 1 elements
# Space: O(1)  — constant auxiliary space (excluding the output array)
```

</details>

<details>
<summary>Optimized: Prefix and Suffix Arrays</summary>

```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n

        # prefix[i] = product of all elements strictly before index i
        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        # suffix[i] = product of all elements strictly after index i
        for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]

        return [prefix[i] * suffix[i] for i in range(n)]

# Time:  O(n) — three linear passes to build prefix, suffix, and result arrays
# Space: O(n) — stores separate prefix and suffix arrays of length n
```

</details>

<details>
<summary>Optimized: Prefix and Suffix in Output Array</summary>

```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer = [1] * len(nums)

        # Forward pass: write the product of elements strictly to the left of i
        left_product = 1
        for i, value in enumerate(nums):
            answer[i] = left_product
            left_product *= value

        # Backward pass: multiply by the product of elements strictly to the right of i
        right_product = 1
        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= right_product
            right_product *= nums[i]

        return answer

# Time:  O(n) — one forward pass and one backward pass over nums
# Space: O(1) — only running product scalars are used (excluding the output array)
```

</details>
