# Solution: Decode Ways

## Baseline
- Let `dp[i]` be the number of valid decodings of the prefix `s[:i]`, with `dp[0] = 1` for the empty prefix.
- For each position `i` from `1` to `len(s)`, a nonzero digit `s[i - 1]` extends all `dp[i - 1]` decodings as a single-digit code.
- If `i >= 2` and the two-digit slice `s[i - 2:i]` is between `10` and `26`, it also extends all `dp[i - 2]` decodings.
- Because each prefix count depends only on the previous two counts, maintain two rolling variables (`two_back` and `previous`) instead of an array.
- Return `previous` after processing the entire string.

## Complexity
**Time**: O(n)
- The loop visits each of the `n` characters in `s` once.
- At each index, checking the 1-digit and 2-digit cases takes O(1) time.

```python
for end in range(1, len(s) + 1):                      # O(n) iterations
    current = previous if s[end - 1] != "0" else 0    # O(1) 1-digit check
    if end >= 2 and 10 <= int(s[end - 2:end]) <= 26:  # O(1) 2-digit check
        current += two_back
```

**Space**: O(1)
- Only three scalar counters (`two_back`, `previous`, `current`) and constant-length 2-character slices are used.

```python
two_back, previous = 0, 1  # O(1) rolling state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        def dfs(i: int) -> int:
            # Reached the end of the string: one valid decoding
            if i == n:
                return 1
            # A leading '0' cannot start any valid code
            if s[i] == "0":
                return 0
            # Take 1 digit
            ways = dfs(i + 1)
            # Take 2 digits if within "10".."26"
            if i + 1 < n and 10 <= int(s[i:i + 2]) <= 26:
                ways += dfs(i + 2)
            return ways

        return dfs(0)

# Time:  O(2^n) — each position can branch into 1-digit and 2-digit recursive calls
# Space: O(n)   — maximum recursion stack depth is n
```

</details>

<details>
<summary>Optimized: Dynamic Programming (Tabulation)</summary>

```python
class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        # dp[i] = number of ways to decode prefix s[:i]
        dp = [0] * (n + 1)
        dp[0] = 1

        for end in range(1, n + 1):
            # Single-digit decoding (1..9)
            if s[end - 1] != "0":
                dp[end] += dp[end - 1]
            # Two-digit decoding (10..26)
            if end >= 2 and 10 <= int(s[end - 2:end]) <= 26:
                dp[end] += dp[end - 2]

        return dp[n]

# Time:  O(n) — single pass filling n + 1 DP entries in O(1) each
# Space: O(n) — stores the DP array of length n + 1
```

</details>

<details>
<summary>Optimized: Space-Optimized DP</summary>

```python
class Solution:
    def numDecodings(self, s: str) -> int:
        # two_back = dp[end - 2], previous = dp[end - 1]
        two_back, previous = 0, 1

        for end in range(1, len(s) + 1):
            # Single-digit decoding (1..9)
            current = previous if s[end - 1] != "0" else 0
            # Two-digit decoding (10..26)
            if end >= 2 and 10 <= int(s[end - 2:end]) <= 26:
                current += two_back
            two_back, previous = previous, current

        return previous

# Time:  O(n) — single pass over all n characters
# Space: O(1) — only rolling scalar variables are stored
```

</details>
