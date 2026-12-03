# Solution: Permutations

## Baseline
- Fix one position `start` at a time in `nums` by swapping each remaining element `nums[i]` (`i >= start`) into `nums[start]`.
- Recurse on `start + 1` to permute the remaining suffix of the array.
- Swap `nums[start]` and `nums[i]` back after returning so the array is restored for the next sibling branch.
- When `start == len(nums)`, append a copy of `nums` to the result list.

## Complexity
**Time**: O(n · n!)
- There are `n!` permutations in total, and copying each completed permutation into `results` takes O(n) time.
- The number of internal nodes in the permutation tree is strictly less than `e · n!`, so total work is O(n · n!).

```python
if start == len(nums):
    results.append(nums.copy())              # O(n) copy × n! leaves
    return
for i in range(start, len(nums)):            # n - start choices at depth start
    nums[start], nums[i] = nums[i], nums[start]
    backtrack(start + 1)
    nums[start], nums[i] = nums[i], nums[start]
```

**Space**: O(n)
- Swapping in place avoids a separate `used` array or `path` buffer, leaving only the O(n) recursion stack (excluding output storage).

```python
backtrack(start + 1)  # recursion depth reaches n -> O(n) stack space
```

## Code
<details>
<summary>Optimized: Backtracking with Visited Array</summary>

```python
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        used = [False] * len(nums)
        path: list[int] = []
        results: list[list[int]] = []

        def backtrack() -> None:
            if len(path) == len(nums):
                results.append(path.copy())
                return

            # Try every element that has not yet been placed in path
            for i, val in enumerate(nums):
                if used[i]:
                    continue
                used[i] = True
                path.append(val)
                backtrack()
                path.pop()
                used[i] = False

        backtrack()
        return results

# Time:  O(n · n!) — generates n! permutations, scanning n entries per call and copying in O(n)
# Space: O(n)      — used array, path buffer, and recursion stack (excluding output)
```

</details>

<details>
<summary>Optimized: In-Place Swapping</summary>

```python
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        results: list[list[int]] = []

        def backtrack(start: int) -> None:
            if start == len(nums):
                results.append(nums.copy())
                return

            # Place each remaining element at index start
            for i in range(start, len(nums)):
                nums[start], nums[i] = nums[i], nums[start]
                backtrack(start + 1)
                nums[start], nums[i] = nums[i], nums[start]  # restore order

        backtrack(0)
        return results

# Time:  O(n · n!) — n! leaves, each copied in O(n) time
# Space: O(n)      — recursion stack of depth n, no extra path/used arrays (excluding output)
```

</details>
