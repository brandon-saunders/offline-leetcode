# Solution: 3Sum

## Baseline
- Sort `nums` so pair sums become monotonic and duplicate values sit adjacent to one another.
- Fix each index `first` from left to right, stopping early if `values[first] > 0` (since no positive suffix can sum to zero) and skipping duplicates of the previous `first` value.
- Run a two-pointer search on the remaining suffix with `left = first + 1` and `right = n - 1`.
- If the triplet sum is negative, increment `left`; if positive, decrement `right`.
- If the sum is zero, record the triplet, move both pointers inward, and skip any adjacent duplicate values for `left` and `right`.

## Complexity
**Time**: O(n²)
- Sorting takes O(n log n) time.
- For each of the O(n) fixed `first` indices, the inner two-pointer scan visits the remaining suffix in O(n) time, giving O(n²) total time.

```python
for first in range(len(values) - 2):          # O(n) outer loop
    left, right = first + 1, len(values) - 1
    while left < right:                       # O(n) inner two-pointer scan
        total = values[first] + values[left] + values[right]
```

**Space**: O(n)
- Creating a sorted copy (`sorted(nums)`) and Python's Timsort workspace use O(n) auxiliary space (excluding the output list of triplets).
- The two-pointer search itself uses O(1) extra space.

```python
values = sorted(nums)  # O(n) auxiliary space for sorted copy
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        seen = set()

        # Check every index triplet (i, j, k) and deduplicate via sorted tuples
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == 0:
                        seen.add(tuple(sorted((nums[i], nums[j], nums[k]))))

        return [list(triplet) for triplet in seen]

# Time:  O(n³) — tests all C(n, 3) index triplets
# Space: O(k)  — stores up to k unique triplets in the deduplication set
```

</details>

<details>
<summary>Optimized: Sort + Two Pointers</summary>

```python
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        values = sorted(nums)
        n = len(values)
        result = []

        for first in range(n - 2):
            # Remaining values are all positive, so no zero-sum triplet is possible
            if values[first] > 0:
                break
            # Skip duplicate first values to avoid duplicate triplets
            if first > 0 and values[first] == values[first - 1]:
                continue

            left, right = first + 1, n - 1
            while left < right:
                total = values[first] + values[left] + values[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([values[first], values[left], values[right]])
                    left += 1
                    right -= 1
                    # Skip duplicate second and third values
                    while left < right and values[left] == values[left - 1]:
                        left += 1
                    while left < right and values[right] == values[right + 1]:
                        right -= 1

        return result

# Time:  O(n²) — O(n log n) sort plus O(n) two-pointer scan for each of O(n) first elements
# Space: O(n)  — sorted copy and Timsort workspace (excluding output list)
```

</details>
