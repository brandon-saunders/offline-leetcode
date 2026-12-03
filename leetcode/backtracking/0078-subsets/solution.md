# Solution: Subsets

## Baseline
- Every subset corresponds to a sequence of include/exclude decisions across the `n` elements in `nums`.
- Use depth-first backtracking with an index `i` and a mutable `path` tracking the currently chosen elements.
- At each index, recurse once skipping `nums[i]`, then append `nums[i]`, recurse again, and pop it to restore `path`.
- When `i == len(nums)`, append a shallow copy `path.copy()` to the result list so later mutations do not affect saved subsets.

## Complexity
**Time**: O(n · 2ⁿ)
- Each of the `n` elements has two choices (include or exclude), producing `2ⁿ` leaf states.
- At each leaf, copying `path` takes up to O(n) time, yielding O(n · 2ⁿ) total time.

```python
if index == len(nums):
    answers.append(path.copy())  # O(n) copy across 2^n leaves
    return
```

**Space**: O(n)
- The recursion stack reaches depth `n` and `path` holds at most `n` elements (excluding the O(n · 2ⁿ) output).

```python
path = []  # O(n) auxiliary space for current subset and call stack
```

## Code
<details>
<summary>Solution: Iterative Cascading</summary>

```python
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        answers = [[]]

        # For each number, clone all existing subsets and append the number to the clones
        for num in nums:
            answers += [subset + [num] for subset in answers]

        return answers

# Time:  O(n · 2ⁿ) — doubles the subset list for each element and copies elements into new lists
# Space: O(1)      — no auxiliary structures beyond the output list itself
```

</details>

<details>
<summary>Optimized: Backtracking</summary>

```python
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        answers = []
        path = []

        def backtrack(index: int) -> None:
            if index == len(nums):
                answers.append(path.copy())
                return

            # Branch 1: exclude nums[index]
            backtrack(index + 1)

            # Branch 2: include nums[index]
            path.append(nums[index])
            backtrack(index + 1)
            path.pop()

        backtrack(0)
        return answers

# Time:  O(n · 2ⁿ) — explores 2ⁿ leaves and copies up to n elements per leaf
# Space: O(n)      — recursion stack and path hold at most n elements (excluding output)
```

</details>
