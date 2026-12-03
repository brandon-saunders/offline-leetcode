# Solution: Word Break

## Baseline
- Let `reachable[end]` indicate whether the prefix `s[:end]` can be segmented into dictionary words, with `reachable[0] = True`.
- Store `wordDict` in a hash set for O(1) average lookup and collect the distinct word lengths to avoid checking impossible splits.
- Iterate `end` from `1` to `len(s)` and test each distinct word length `size <= end`.
- If `reachable[end - size]` is true and `s[end - size:end]` is in the set, mark `reachable[end] = True` and break early.
- Return `reachable[len(s)]`.

## Complexity
**Time**: O(W + n · L²)
- Let `n = len(s)`, `W` be the total character count of `wordDict`, and `L` be the maximum word length.
- Building the word set takes O(W) time.
- Each of the `n` prefix endpoints tests at most `L` distinct word lengths, and slicing/hashing a candidate of length up to `L` takes O(L) time, giving O(n · L²).

```python
for end in range(1, len(s) + 1):                           # O(n) endpoints
    for size in lengths:                                   # at most O(L) lengths
        if reachable[end - size] and s[end - size:end] in words:  # O(L) slice & hash
            reachable[end] = True
            break
```

**Space**: O(n + W)
- The `reachable` boolean array uses O(n) space, and the hash set of dictionary words uses O(W) space (plus at most O(L) for distinct lengths and temporary slices).

```python
words = set(wordDict)              # O(W) dictionary storage
reachable = [False] * (len(s) + 1) # O(n) DP array
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        words = set(wordDict)
        n = len(s)

        def dfs(start: int) -> bool:
            # Entire string has been segmented
            if start == n:
                return True
            # Try every possible next word ending at `end`
            for end in range(start + 1, n + 1):
                if s[start:end] in words and dfs(end):
                    return True
            return False

        return dfs(0)

# Time:  O(2^n)   — every index can split or not split without memoization
# Space: O(n + W) — recursion stack up to depth n plus the dictionary set
```

</details>

<details>
<summary>Optimized: Dynamic Programming</summary>

```python
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        words = set(wordDict)
        # Only test lengths that actually appear in the dictionary
        lengths = sorted({len(word) for word in words})
        reachable = [False] * (len(s) + 1)
        reachable[0] = True  # Empty prefix is always segmentable

        for end in range(1, len(s) + 1):
            for size in lengths:
                if size > end:
                    break
                if reachable[end - size] and s[end - size:end] in words:
                    reachable[end] = True
                    break

        return reachable[-1]

# Time:  O(W + n · L²) — O(W) to build the set; n endpoints × up to L lengths × O(L) slice/hash
# Space: O(n + W)      — DP array of size n + 1 plus the dictionary set
```

</details>
