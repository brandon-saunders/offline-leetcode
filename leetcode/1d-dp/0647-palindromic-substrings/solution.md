# Solution: Palindromic Substrings

## Baseline
- Every palindrome is centered either on a single character (odd length) or on the gap between two adjacent characters (even length).
- Iterate through every index `i` in `s` and start two expansions: `(i, i)` for odd palindromes and `(i, i + 1)` for even palindromes.
- Expand `left` and `right` outward while both are in bounds and `s[left] == s[right]`, incrementing the count on each match.
- Stop expanding a center as soon as characters mismatch, since no longer palindrome can share that center.
- Return the total count after processing all centers.

## Complexity
**Time**: O(n²)
- There are `2n` possible centers (`n` single characters and `n` gaps).
- Each center expands outward at most `n / 2` steps, taking O(n) time in the worst case (e.g., `"aaaa..."`).
- Multiplying `2n` centers by O(n) expansion yields O(n²) total time.

```python
for center in range(len(s)):                                       # O(n) centers
    for left, right in ((center, center), (center, center + 1)):   # 2 center types
        while left >= 0 and right < len(s) and s[left] == s[right]:  # O(n) expansion
            count += 1
            left -= 1
            right += 1
```

**Space**: O(1)
- Only a constant number of integer variables (`count`, `center`, `left`, `right`) are used.

```python
count = 0  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = 0

        # Check every substring s[i:j] for palindrome symmetry
        for i in range(n):
            for j in range(i + 1, n + 1):
                sub = s[i:j]
                if sub == sub[::-1]:
                    count += 1

        return count

# Time:  O(n³) — O(n²) substrings, each checked for palindrome in O(n) time
# Space: O(n)  — slicing creates substrings of length up to n
```

</details>

<details>
<summary>Optimized: Dynamic Programming</summary>

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        # dp[i][j] is True if s[i:j+1] is a palindrome
        dp = [[False] * n for _ in range(n)]
        count = 0

        # Fill bottom-up so inner subproblems dp[i+1][j-1] are ready
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    count += 1

        return count

# Time:  O(n²) — fills the upper triangle of an n × n DP table in O(1) per cell
# Space: O(n²) — stores the n × n boolean DP table
```

</details>

<details>
<summary>Optimized: Expand Around Center</summary>

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        for center in range(len(s)):
            # Expand odd-length (center, center) and even-length (center, center + 1) palindromes
            for left, right in ((center, center), (center, center + 1)):
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    count += 1
                    left -= 1
                    right += 1

        return count

# Time:  O(n²) — 2n centers, each expanding up to O(n) steps
# Space: O(1)  — only index and counter variables are stored
```

</details>

## Bonus
### Manacher's Algorithm
- Insert `#` delimiters between characters of `s` so both odd- and even-length palindromes share uniform single-index centers in the transformed string `t`.
- Maintain the rightmost palindrome's `center` and `right` boundary to initialize each radius `p[i]` from its mirrored position `2 * center - i` before expanding beyond `right`.
- Sum `(r + 1) // 2` across all radii `r` in `p`, since each radius in `t` counts that many distinct palindromic substrings in `s`.

**Time**: O(n) — right boundary only advances monotonically across the transformed string
**Space**: O(n) — stores the transformed string and radius array

<details>
<summary>Manacher's Algorithm</summary>

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        # Insert '#' between characters to unify odd and even palindromes
        t = "#" + "#".join(s) + "#"
        n = len(t)
        p = [0] * n  # p[i] = palindrome radius centered at i in t
        center = right = 0

        for i in range(n):
            if i < right:
                p[i] = min(right - i, p[2 * center - i])
            while i - p[i] - 1 >= 0 and i + p[i] + 1 < n and t[i - p[i] - 1] == t[i + p[i] + 1]:
                p[i] += 1
            if i + p[i] > right:
                center, right = i, i + p[i]

        # Each radius r in t corresponds to (r + 1) // 2 palindromes in s
        return sum((r + 1) // 2 for r in p)

# Time:  O(n) — right boundary only advances monotonically across the transformed string
# Space: O(n) — stores the transformed string and radius array
```

</details>
