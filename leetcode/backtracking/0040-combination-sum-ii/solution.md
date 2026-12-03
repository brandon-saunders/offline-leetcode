# Solution: Combination Sum II

## Baseline
- Sort `candidates` so equal values are adjacent and overshooting candidates can terminate the loop early.
- Use DFS backtracking with `(start, remaining)` where each element can be used at most once.
- When `remaining == 0`, append a copy of `path` to the results.
- Loop `i` from `start` to `len(candidates) - 1`; break if `candidates[i] > remaining`, and skip `candidates[i]` if `i > start` and `candidates[i] == candidates[i - 1]` to avoid duplicate sibling branches.
- Otherwise append `candidates[i]`, recurse with `(i + 1, remaining - candidates[i])`, and pop afterward.

## Complexity
**Time**: O(n · 2ⁿ)
- Each of the `n` elements is either included or excluded, yielding at most 2ⁿ explored subsets in the worst case.
- Copying each valid combination takes up to O(n) time, dominating the O(n log n) initial sort.

```python
for i in range(start, len(ordered)):          # explores at most 2^n subsets
    if ordered[i] > remaining:
        break                                 # prune remaining larger values
    if i > start and ordered[i] == ordered[i - 1]:
        continue                              # skip duplicate sibling branch
    path.append(ordered[i])
    backtrack(i + 1, remaining - ordered[i])
    path.pop()
```

**Space**: O(n)
- The recursion stack, current `path`, and sorted copy each require at most O(n) space (excluding output storage).

```python
ordered = sorted(candidates)  # O(n) sorted copy
path: list[int] = []          # O(n) path + O(n) recursion stack
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        ordered = sorted(candidates)
        seen: set[tuple[int, ...]] = set()
        path: list[int] = []

        def backtrack(index: int, remaining: int) -> None:
            if remaining == 0:
                seen.add(tuple(path))  # deduplicate after generating combinations
                return
            if index == len(ordered) or remaining < 0:
                return

            # Include ordered[index]
            path.append(ordered[index])
            backtrack(index + 1, remaining - ordered[index])
            path.pop()

            # Exclude ordered[index]
            backtrack(index + 1, remaining)

        backtrack(0, target)
        return [list(combo) for combo in seen]

# Time:  O(n · 2ⁿ) — explores all 2ⁿ pick/skip states without skipping duplicate siblings
# Space: O(n · 2ⁿ) — stores unique combinations in a hash set plus O(n) recursion stack
```

</details>

<details>
<summary>Optimized: Sorted Backtracking with Duplicate Skipping</summary>

```python
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        ordered = sorted(candidates)
        results: list[list[int]] = []
        path: list[int] = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                results.append(path.copy())
                return

            for i in range(start, len(ordered)):
                val = ordered[i]
                # All subsequent elements are >= val, so stop early
                if val > remaining:
                    break
                # Skip duplicate values at the same recursion depth
                if i > start and val == ordered[i - 1]:
                    continue

                path.append(val)
                backtrack(i + 1, remaining - val)  # i + 1 prevents reusing the same index
                path.pop()

        backtrack(0, target)
        return results

# Time:  O(n · 2ⁿ) — O(n log n) sort plus pruned subset search and O(n) copies
# Space: O(n)      — sorted copy, path buffer, and recursion stack (excluding output)
```

</details>
