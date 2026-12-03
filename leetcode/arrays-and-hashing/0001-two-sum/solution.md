# Solution: Two Sum

## Baseline
- Maintain a hash map `seen` that maps each previously visited number to its index.
- Iterate through `nums` once; for each element `num` at index `i`, compute its complement `needed = target - num`.
- Check if `needed` is already in `seen` **before** inserting `num`, which prevents an element from matching itself while allowing duplicate values to pair up.
- When `needed` is found, immediately return `[seen[needed], i]`.

## Complexity
**Time**: O(n)
- The array is traversed once in O(n) steps.
- Each hash map lookup and insertion takes O(1) average time.

```python
for i, num in enumerate(nums):  # O(n) iterations
    needed = target - num
    if needed in seen:          # O(1) average lookup
        return [seen[needed], i]
    seen[num] = i               # O(1) average insert
```

**Space**: O(n)
- In the worst case, the hash map stores up to `n - 1` value-to-index entries before finding the matching pair.

```python
seen = {}  # stores up to O(n) entries
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        # Check every distinct pair of indices (i, j)
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []

# Time:  O(n²) — nested loops inspect all n(n - 1)/2 pairs
# Space: O(1) — uses only loop index variables
```

</details>

<details>
<summary>Optimized: Hash Map</summary>

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            needed = target - num
            # Check before inserting so an element cannot match itself
            if needed in seen:
                return [seen[needed], i]
            seen[num] = i
        return []

# Time:  O(n) — single pass with O(1) average hash map lookups and inserts
# Space: O(n) — stores up to n elements in the hash map
```

</details>
