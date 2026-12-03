# Solution: Median of Two Sorted Arrays

## Baseline
- Swap the arrays if needed so `a` is the shorter array, ensuring the binary search runs over at most `min(m, n)` positions.
- Binary-search a cut `i` in `a` and derive the complementary cut `j = (m + n + 1) // 2 - i` in `b` so the left half holds exactly half the elements (plus one when the total is odd).
- Use `-inf` and `+inf` for out-of-bounds boundary values beside each cut.
- Adjust `i` left if `a_left > b_right` or right if `b_left > a_right` until both cross-boundary inequalities hold.
- Once valid, return `max(a_left, b_left)` for an odd total length, or the average of `max(a_left, b_left)` and `min(a_right, b_right)` for an even total length.

## Complexity
**Time**: O(log(min(m, n)))
- Binary search operates on the cut index `i` in `[0, len(a)]` where `a` is the shorter array.
- Each iteration performs O(1) boundary lookups and halves the search interval.

```python
low, high = 0, m                 # m = min(len(nums1), len(nums2))
while low <= high:               # O(log(min(m, n))) iterations
    i = (low + high) // 2
    j = half - i
```

**Space**: O(1)
- Only scalar indices and the four boundary values are stored; neither array is copied or merged.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m, n = len(nums1), len(nums2)
        total = m + n
        i = j = 0
        prev = curr = 0

        # Advance two pointers until reaching the middle index (total // 2)
        for _ in range(total // 2 + 1):
            prev = curr
            if i < m and (j >= n or nums1[i] <= nums2[j]):
                curr = nums1[i]
                i += 1
            else:
                curr = nums2[j]
                j += 1

        if total % 2 == 1:
            return float(curr)
        return (prev + curr) / 2

# Time:  O(m + n) — scans up to half of the combined arrays
# Space: O(1) — tracks only two pointers and the last two merged values
```

</details>

<details>
<summary>Optimized: Binary Search on Partition</summary>

```python
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # Always binary-search the shorter array so j stays within [0, len(b)]
        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a

        m, n = len(a), len(b)
        half = (m + n + 1) // 2
        low, high = 0, m

        while low <= high:
            i = (low + high) // 2
            j = half - i

            # Sentinel infinities handle cuts at the very start or end of an array
            a_left = a[i - 1] if i > 0 else float("-inf")
            a_right = a[i] if i < m else float("inf")
            b_left = b[j - 1] if j > 0 else float("-inf")
            b_right = b[j] if j < n else float("inf")

            if a_left > b_right:
                high = i - 1
            elif b_left > a_right:
                low = i + 1
            elif (m + n) % 2 == 1:
                return float(max(a_left, b_left))
            else:
                return (max(a_left, b_left) + min(a_right, b_right)) / 2

        raise AssertionError("Inputs must be sorted")

# Time:  O(log(min(m, n))) — binary search over the shorter array's partition index
# Space: O(1) — uses only constant pointer and boundary variables
```

</details>
