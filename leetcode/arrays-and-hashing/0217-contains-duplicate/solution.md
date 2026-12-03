# Solution: Contains Duplicate

## Baseline
- Maintain a hash set `seen` to store values encountered so far.
- Iterate through each number in `nums`.
- If the current number is already in `seen`, return `True` immediately.
- Otherwise insert it into `seen`, and return `False` if the loop finishes without finding any duplicate.

## Complexity
**Time**: O(n)
- The loop visits each of the `n` elements at most once.
- Each hash set lookup and insertion takes O(1) average time, yielding O(n) total time.

```python
for value in nums:       # O(n) elements
    if value in seen:    # O(1) average hash lookup
        return True
    seen.add(value)      # O(1) average hash insertion
```

**Space**: O(n)
- In the worst case where all elements are distinct, `seen` stores all `n` numbers.

```python
seen = set()  # holds up to n elements -> O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)

        # Check every pair of indices (i, j) for equal values
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] == nums[j]:
                    return True

        return False

# Time:  O(n²) — compares up to n(n - 1) / 2 pairs
# Space: O(1)  — no auxiliary data structures used
```

</details>

<details>
<summary>Optimized: Sorting</summary>

```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        nums_sorted = sorted(nums)

        # Duplicates become adjacent after sorting
        for i in range(1, len(nums_sorted)):
            if nums_sorted[i] == nums_sorted[i - 1]:
                return True

        return False

# Time:  O(n log n) — dominated by sorting the array
# Space: O(n)       — sorted() allocates a new list of length n (O(1) with in-place heapsort)
```

</details>

<details>
<summary>Optimized: Hash Set</summary>

```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()

        for value in nums:
            # Return early as soon as a repeated value is found
            if value in seen:
                return True
            seen.add(value)

        return False

# Time:  O(n) — single pass with O(1) average set lookups and insertions
# Space: O(n) — hash set stores up to n distinct values
```

</details>
