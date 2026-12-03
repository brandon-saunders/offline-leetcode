# Solution: Combination Sum

## Baseline
- Sort `candidates` so values are explored in nondecreasing order and remaining branches can be pruned early.
- Use DFS backtracking with `(start, remaining)` to build combinations without producing duplicate orderings.
- When `remaining == 0`, append a copy of the current `path` to the results.
- Loop `i` from `start` to `len(candidates) - 1`; break immediately if `candidates[i] > remaining` since all later values are also too large.
- Otherwise append `candidates[i]`, recurse with `(i, remaining - candidates[i])` to allow reusing the same element, and pop afterward.

## Complexity
**Time**: O(n^(T/m + 1))
- Let `n = len(candidates)`, `T = target`, and `m = min(candidates)`; the recursion depth is at most `T / m`.
- Each node branches up to `n` ways, giving at most O(n^(T/m + 1)) visited nodes in the search tree.
- Sorting `candidates` upfront takes O(n log n), which is dominated by the exponential search.

```python
for i in range(start, len(values)):      # up to n branches per level
    if values[i] > remaining:
        break                            # prune larger candidates
    path.append(values[i])
    backtrack(i, remaining - values[i])  # depth at most T / m
    path.pop()
```

**Space**: O(T/m)
- The recursion stack and current `path` each grow to at most `T / m` elements (excluding output storage).
- Sorting a copy of `candidates` uses an additional O(n) space.

```python
path: list[int] = []  # length <= T / m
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        results: list[list[int]] = []
        path: list[int] = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                results.append(path.copy())
                return
            if remaining < 0:
                return

            # Try every candidate from start onward without sorting or early break
            for i in range(start, len(candidates)):
                path.append(candidates[i])
                backtrack(i, remaining - candidates[i])  # allow reuse of index i
                path.pop()

        backtrack(0, target)
        return results

# Time:  O(n^(T/m + 1)) — explores all branches up to depth T/m without early pruning
# Space: O(T/m)         — recursion stack and path buffer (excluding output)
```

</details>

<details>
<summary>Optimized: Sorted Backtracking with Pruning</summary>

```python
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        values = sorted(candidates)
        results: list[list[int]] = []
        path: list[int] = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                results.append(path.copy())
                return

            for i in range(start, len(values)):
                val = values[i]
                # Because values is sorted, no later candidate can fit
                if val > remaining:
                    break
                path.append(val)
                backtrack(i, remaining - val)  # pass i (not i + 1) to allow reuse
                path.pop()

        backtrack(0, target)
        return results

# Time:  O(n^(T/m + 1)) — O(n log n) sort plus pruned search tree of depth at most T/m
# Space: O(T/m + n)     — recursion stack and path O(T/m), plus O(n) sorted copy (excluding output)
```

</details>
