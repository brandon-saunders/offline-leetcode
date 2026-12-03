# Solution: Longest Consecutive Sequence

## Baseline
- Insert all numbers from `nums` into a hash set for O(1) membership lookups and automatic deduplication.
- Iterate over each unique value `start` in the hash set.
- Skip `start` if `start - 1` is already in the set, ensuring sequences are only counted from their true beginning.
- Otherwise, increment `end` while `end + 1` exists in the set to measure the full length of the consecutive run.
- Track and return the maximum run length found.

## Complexity
**Time**: O(n)
- Building the hash set takes O(n) expected time.
- Because the `while` loop only runs when `start - 1` is absent, each distinct element is visited at most twice (once in the outer loop and once in an inner extension), giving O(n) total time.

```python
for start in values:               # O(n) unique values
    if start - 1 in values:        # skip non-starts so each run is walked once
        continue
    end = start
    while end + 1 in values:       # at most n total increments across all iterations
        end += 1
```

**Space**: O(n)
- The hash set stores up to `n` distinct integers from `nums`.

```python
values = set(nums)  # O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        longest = 0

        # Try starting a consecutive sequence from every element
        for num in nums:
            current = num
            length = 1
            # Linearly search for the next consecutive integer
            while current + 1 in nums:
                current += 1
                length += 1
            longest = max(longest, length)

        return longest

# Time:  O(n³) — n starting elements, up to n extensions, each taking O(n) linear search
# Space: O(1)  — only integer counters are used
```

</details>

<details>
<summary>Optimized: Sorting</summary>

```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0

        nums_sorted = sorted(nums)
        longest = 1
        current = 1

        # Scan adjacent elements, skipping duplicates and resetting on gaps
        for i in range(1, len(nums_sorted)):
            if nums_sorted[i] == nums_sorted[i - 1]:
                continue
            if nums_sorted[i] == nums_sorted[i - 1] + 1:
                current += 1
            else:
                current = 1
            longest = max(longest, current)

        return longest

# Time:  O(n log n) — dominated by sorting the array
# Space: O(n)       — sorted() creates a new list of length n (O(1) if sorted in place)
```

</details>

<details>
<summary>Optimized: Hash Set</summary>

```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        values = set(nums)
        longest = 0

        for start in values:
            # Only begin counting at the start of a consecutive run
            if start - 1 in values:
                continue
            end = start
            while end + 1 in values:
                end += 1
            longest = max(longest, end - start + 1)

        return longest

# Time:  O(n) — each element is processed at most twice with O(1) average set lookups
# Space: O(n) — hash set stores up to n distinct numbers
```

</details>
