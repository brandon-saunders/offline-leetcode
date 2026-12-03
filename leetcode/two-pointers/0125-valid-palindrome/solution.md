# Solution: Valid Palindrome

## Baseline
- Place `left` and `right` pointers at the start and end of `s` to compare characters in place without allocating a filtered copy.
- Advance `left` or retreat `right` whenever either points to a non-alphanumeric character.
- When both characters are alphanumeric, compare their lowercase forms and return `False` on any mismatch.
- Move both pointers inward on a match, returning `True` once the pointers meet or cross.

## Complexity
**Time**: O(n)
- Each iteration moves at least one pointer inward by one step until `left >= right`.
- Every character in `s` is inspected at most once in O(1) time, giving O(n) total time.

```python
while left < right:              # at most n steps total
    if not s[left].isalnum():
        left += 1
    elif not s[right].isalnum():
        right -= 1
    ...
```

**Space**: O(1)
- Only two integer pointers (`left`, `right`) are stored, avoiding any O(n) filtered or reversed string copies.

```python
left, right = 0, len(s) - 1  # O(1) auxiliary pointers
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Keep only lowercase alphanumeric characters in a new string
        filtered = "".join(ch.lower() for ch in s if ch.isalnum())
        return filtered == filtered[::-1]

# Time:  O(n) — filters the string and compares it with its reverse
# Space: O(n) — allocates filtered and reversed copies of length up to n
```

</details>

<details>
<summary>Optimized: Two Pointers</summary>

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1       # Skip non-alphanumeric on the left
            elif not s[right].isalnum():
                right -= 1      # Skip non-alphanumeric on the right
            elif s[left].lower() != s[right].lower():
                return False    # Mismatch proves s is not a palindrome
            else:
                left += 1
                right -= 1

        return True

# Time:  O(n) — each character is visited at most once
# Space: O(1) — only two index pointers are used
```

</details>
