from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("s", "expected"), [
    param("12", 2, id="example-1"),
    param("226", 3, id="example-2"),
    param("06", 0, id="example-3"),
    param("11106", 2, id="zero-grouping", marks=hint("Each 0 must pair with the digit before it: 1 1 10 6 and 11 10 6.")),
    param("0", 0, id="single-zero", marks=hint("A lone 0 maps to no letter.")),
    param("1", 1, id="single-one", marks=hint("One nonzero digit decodes one way.")),
    param("9", 1, id="single-nine", marks=hint("One nonzero digit decodes one way.")),
    param("10", 1, id="ten", marks=hint("10 is only 'J'; the 0 cannot stand alone.")),
    param("20", 1, id="twenty", marks=hint("20 is only 'T'; the 0 cannot stand alone.")),
    param("30", 0, id="thirty", marks=hint("30 is above 26 and 0 alone is invalid, so there are no decodings.")),
    param("100", 0, id="double-zero", marks=hint("The second 0 has no valid partner, since 00 is not a code.")),
    param("101", 1, id="zero-in-middle", marks=hint("10 must pair, leaving 1: one decoding.")),
    param("2101", 1, id="zero-forces-pair", marks=hint("The 0 forces 10, which forces 2 and 1 to stand alone.")),
    param("27", 1, id="just-above-26", marks=hint("27 is not a letter, so only 2 7 works.")),
    param("26", 2, id="exactly-26", marks=hint("26 is the largest two-digit code: 2 6 and 26.")),
    param("301", 0, id="thirty-in-middle", marks=hint("The 0 after 3 cannot pair (30 > 26) or stand alone.")),
    param("1001", 0, id="zero-zero-middle", marks=hint("00 is not a code and the second 0 cannot stand alone.")),
    param("1" * 45, 1836311903, id="ones-45", marks=hint("45 ones give a Fibonacci count. Recursion without memo is too slow.")),
    param("10" * 50, 1, id="alternating-10", marks=hint("Every 0 locks its 1 into a pair, so there is one decoding.")),
    param("9" * 100, 1, id="all-nines", marks=hint("99 is above 26, so every digit stands alone.")),
    param("1" * 98 + "00", 0, id="trailing-double-zero", marks=hint("The last 0 has no valid partner, so the answer is 0.")),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the three LeetCode examples plus zeros in every position, 26 versus 27,
    and 100-character strings.

    - A single digit counts only if it is not '0'. A two-digit code counts only if it is between 10 and 26, so '06' is not valid.
    - dp[0] = 1 for the empty prefix. Check that the two-digit step reads s[i - 2:i], not s[i - 1:i + 1].
    - A 0 that cannot pair with the digit before it ('30', '100') makes the answer 0, not a skipped character.
    - Recursion without memo on '1' * 45 makes about 2^45 calls. Use a rolling two-variable DP.
    """
    assert Solution().numDecodings(s) == expected


def count_splits(s):
    if not s:
        return 1
    if s[0] == "0":
        return 0
    total = count_splits(s[1:])
    if len(s) >= 2 and int(s[:2]) <= 26:
        total += count_splits(s[2:])
    return total


def test_short_strings_against_explicit_splitting():
    """Brute-force check: every string of length 1-5 over digits 0, 1, 2, 6, 7, compared against a
    recursive split that tries one digit and then two digits. The Message line shows the string.

    - Strings with 0 are the usual cause: a 0 is valid only as the second digit of 10 or 20.
    - Check the 26 / 27 boundary: '26' adds a two-digit decoding, '27' does not.
    - Check that the two-digit check rejects a leading 0, such as '06'.
    """
    solver = Solution()
    for size in range(1, 6):
        for digits in product("01267", repeat=size):
            s = "".join(digits)
            assert solver.numDecodings(s) == count_splits(s), s


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
