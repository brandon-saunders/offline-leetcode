# Solution: Multiply Strings

## Baseline
- Allocate an integer array `places` of length `m + n` (initialized to zeros) to hold the decimal digits of the product, since multiplying an `m`-digit and `n`-digit number produces at most `m + n` digits.
- For every pair of digit indices `(i, j)` in `num1` and `num2`, add their integer product directly to `places[i + j + 1]`.
- After accumulating all pairwise products, sweep `places` from right to left, storing `places[k] % 10` at `k` and adding `places[k] // 10` as a carry into `places[k - 1]`.
- Convert the array to a string, strip leading zeros, and return `"0"` if the result is empty.

## Complexity
**Time**: O(m · n)
- The nested loops visit every pair of digits `(i, j)` across `num1` (length `m`) and `num2` (length `n`), doing O(1) work per pair.
- The final carry-propagation pass and string construction each take O(m + n) time, which is dominated by O(m · n).

```python
for i, a in enumerate(num1):              # O(m)
    for j, b in enumerate(num2):          # O(n) -> O(m * n) total
        places[i + j + 1] += (ord(a) - ord("0")) * (ord(b) - ord("0"))
```

**Space**: O(m + n)
- The `places` array stores `m + n` integer slots for the accumulated digit positions.
- Converting `places` into the final output string also takes O(m + n) space.

```python
places = [0] * (len(num1) + len(num2))    # O(m + n) space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        def add_strings(a: str, b: str) -> str:
            i, j, carry = len(a) - 1, len(b) - 1, 0
            out = []
            while i >= 0 or j >= 0 or carry:
                total = carry
                if i >= 0:
                    total += ord(a[i]) - ord("0")
                    i -= 1
                if j >= 0:
                    total += ord(b[j]) - ord("0")
                    j -= 1
                carry, digit = divmod(total, 10)
                out.append(str(digit))
            return "".join(reversed(out))

        result = "0"
        # Multiply num1 by each digit of num2 from right to left and add the shifted partial product
        for shift, ch in enumerate(reversed(num2)):
            digit = ord(ch) - ord("0")
            carry = 0
            partial = ["0"] * shift
            for a in reversed(num1):
                carry, rem = divmod((ord(a) - ord("0")) * digit + carry, 10)
                partial.append(str(rem))
            if carry:
                partial.append(str(carry))
            result = add_strings(result, "".join(reversed(partial)))

        return result

# Time:  O(n * (m + n)) — n partial products, each built in O(m + n) and summed in O(m + n)
# Space: O(m + n)       — stores partial products and the running sum string
```

</details>

<details>
<summary>Optimized: Grade-School Multiplication</summary>

```python
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # Product of m-digit and n-digit numbers has at most m + n digits
        places = [0] * (len(num1) + len(num2))

        # Accumulate every digit-pair product at its corresponding place value
        for i, a in enumerate(num1):
            for j, b in enumerate(num2):
                places[i + j + 1] += (ord(a) - ord("0")) * (ord(b) - ord("0"))

        # Propagate carries from right to left
        for k in range(len(places) - 1, 0, -1):
            carry, places[k] = divmod(places[k], 10)
            places[k - 1] += carry

        # Strip leading zeros while keeping a single "0" when the product is zero
        return "".join(map(str, places)).lstrip("0") or "0"

# Time:  O(m * n) — nested loops compute all pairwise digit products; carry pass is O(m + n)
# Space: O(m + n) — stores the m + n digit slots and output string
```

</details>
