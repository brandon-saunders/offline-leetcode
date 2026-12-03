# Solution: Longest Palindromic Substring

## Baseline
- A palindrome mirrors itself around a center, which is either a single character (odd length) or a gap between two characters (even length).
- Iterate through every index in `s` and treat both `(i, i)` and `(i, i + 1)` as starting centers.
- Expand `left` and `right` outward while both are in bounds and `s[left] == s[right]`.
- Track only the best `(start, length)` found so far instead of slicing substrings during the loop.
- Return `s[best_start:best_start + best_length]` once all centers have been checked.

## Complexity
**Time**: O(n²)
- There are `2n` possible centers (`n` characters and `n` gaps).
- Each center can expand outward at most `n / 2` steps, giving O(n) work per center.
- Multiplying `2n` centers by O(n) expansion yields O(n²) total time.

```python
for center in range(len(s)):                                       # O(n) centers
    for left, right in ((center, center), (center, center + 1)):   # 2 center types
        while left >= 0 and right < len(s) and s[left] == s[right]:  # O(n) expansion
            left -= 1
            right += 1
```

**Space**: O(1)
- Only a fixed number of integer pointers (`best_start`, `best_length`, `left`, `right`) are stored during traversal.
- Slicing is deferred until the final `return`, avoiding extra O(n) copies inside the loop.

```python
best_start, best_length = 0, 1  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = ""
        n = len(s)

        # Check every possible substring s[i:j]
        for i in range(n):
            for j in range(i + 1, n + 1):
                sub = s[i:j]
                # Keep the substring if it is a palindrome and longer than the current best
                if len(sub) > len(best) and sub == sub[::-1]:
                    best = sub

        return best

# Time:  O(n³) — O(n²) substrings, each checked for palindrome in O(n) time
# Space: O(n)  — slicing creates substrings of length up to n
```

</details>

<details>
<summary>Optimized: Dynamic Programming</summary>

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        # dp[i][j] is True if s[i:j+1] is a palindrome
        dp = [[False] * n for _ in range(n)]
        best_start, best_length = 0, 1

        # Fill table from bottom-right so inner subproblems dp[i+1][j-1] are already solved
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    length = j - i + 1
                    if length > best_length:
                        best_start, best_length = i, length

        return s[best_start:best_start + best_length]

# Time:  O(n²) — fills the upper triangle of an n × n DP table in O(1) per cell
# Space: O(n²) — stores the n × n boolean DP table
```

</details>

<details>
<summary>Optimized: Expand Around Center</summary>

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        best_start, best_length = 0, 1

        for center in range(len(s)):
            # Check odd-length (center, center) and even-length (center, center + 1) palindromes
            for left, right in ((center, center), (center, center + 1)):
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    length = right - left + 1
                    if length > best_length:
                        best_start, best_length = left, length
                    left -= 1
                    right += 1

        return s[best_start:best_start + best_length]

# Time:  O(n²) — 2n centers, each expanding up to O(n) steps
# Space: O(1)  — only index variables are tracked (excluding output slice)
```

</details>

## Bonus
### Manacher's Algorithm
- Transform `s` by inserting `#` delimiters between characters so every odd- and even-length palindrome becomes an odd-length palindrome in `t`.
- Track the rightmost palindrome's `center` and `right` boundary, initializing `p[i]` from its mirrored index `2 * center - i` whenever `i < right`.
- Expand `p[i]` outward only beyond `right` and update `(center, right)` whenever the expansion extends further right.
- Map the maximum radius `max_len` at `best_center` back to the original string slice `s[(best_center - max_len) // 2 : start + max_len]`.

**Time**: O(n) — right boundary only moves forward across the transformed string
**Space**: O(n) — stores the transformed string and radius array

<details>
<summary>Manacher's Algorithm</summary>

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Insert '#' between characters to unify odd and even length palindromes
        t = "#" + "#".join(s) + "#"
        n = len(t)
        p = [0] * n  # p[i] = palindrome radius centered at i
        center = right = 0

        for i in range(n):
            # Mirror radius from the rightmost palindrome if i is inside it
            if i < right:
                p[i] = min(right - i, p[2 * center - i])
            # Expand around i
            while i - p[i] - 1 >= 0 and i + p[i] + 1 < n and t[i - p[i] - 1] == t[i + p[i] + 1]:
                p[i] += 1
            # Update rightmost boundary
            if i + p[i] > right:
                center, right = i, i + p[i]

        max_len, best_center = max((radius, idx) for idx, radius in enumerate(p))
        start = (best_center - max_len) // 2
        return s[start:start + max_len]

# Time:  O(n) — right boundary only moves forward across the transformed string
# Space: O(n) — stores the transformed string and radius array
```

</details>
