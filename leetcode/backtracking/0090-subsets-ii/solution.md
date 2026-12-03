# Solution: Subsets II

## Baseline
- Sort `nums` so identical values are adjacent.
- Run backtracking `visit(start)` that records `path.copy()` at every call and loops `i` from `start` to `len(nums) - 1`.
- Skip index `i` whenever `i > start and nums[i] == nums[i - 1]` so duplicate values are not chosen as siblings at the same recursion depth.
- Append `nums[i]`, recurse with `i + 1` (allowing duplicate values at deeper levels), and pop `nums[i]` on backtrack.

## Complexity
**Time**: O(n · 2ⁿ)
- Sorting takes O(n log n), which is dominated by subset generation.
- There are at most `2ⁿ` unique subsets, and copying `path` at each call takes up to O(n) time, giving O(n · 2ⁿ) total time.

```python
def visit(start: int) -> None:
    answer.append(path.copy())                      # O(n) copy per unique subset (at most 2^n)
    for i in range(start, len(values)):
        if i > start and values[i] == values[i - 1]:
            continue                                # skip duplicate siblings
        path.append(values[i])
        visit(i + 1)
        path.pop()
```

**Space**: O(n)
- The sorted copy, `path`, and recursion stack each use O(n) auxiliary space (excluding the O(n · 2ⁿ) output).

```python
values = sorted(nums)  # O(n) sorted copy
path = []              # O(n) current subset + O(n) recursion stack
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        seen = set()

        # Enumerate all 2^n subsets via bitmasks and deduplicate sorted tuples in a set
        for mask in range(1 << n):
            subset = tuple(sorted(nums[i] for i in range(n) if mask & (1 << i)))
            seen.add(subset)

        return [list(subset) for subset in seen]

# Time:  O(n log n · 2ⁿ) — generates all 2ⁿ subsets and sorts each of length up to n
# Space: O(n · 2ⁿ)       — stores all unique subsets in the hash set
```

</details>

<details>
<summary>Optimized: Sort and Backtrack with Duplicate Skipping</summary>

```python
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        values = sorted(nums)
        answer = []
        path = []

        def visit(start: int) -> None:
            answer.append(path.copy())
            for i in range(start, len(values)):
                # Skip duplicate values at the same recursion level to avoid duplicate subsets
                if i > start and values[i] == values[i - 1]:
                    continue
                path.append(values[i])
                visit(i + 1)
                path.pop()

        visit(0)
        return answer

# Time:  O(n · 2ⁿ) — O(n log n) sort plus at most 2ⁿ subsets copied in O(n) each
# Space: O(n)      — sorted copy, path, and recursion stack (excluding output)
```

</details>
