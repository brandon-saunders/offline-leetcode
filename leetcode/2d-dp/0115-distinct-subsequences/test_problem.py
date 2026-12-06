from itertools import combinations, product
from math import comb
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("s", "t", "expected"), [
    param("rabbbit", "rabbit", 3, id="example-1"),
    param("babgbag", "bag", 5, id="example-2"),
    param("a", "a", 1, id="single-match", marks=hint("One way to pick 'a'.")),
    param("a", "b", 0, id="single-miss", marks=hint("No match.")),
    param("a", "aa", 0, id="t-longer", marks=hint("t is longer than s, so 0. Each character of s is used at most once.")),
    param("aa", "aa", 1, id="equal-strings", marks=hint("Equal strings have exactly one selection.")),
    param("aaaaa", "aa", 10, id="choose-two", marks=hint("Choose 2 of the 5 a's: C(5, 2) = 10.")),
    param("abc", "acb", 0, id="order-matters", marks=hint("A subsequence keeps the order of s, so 'acb' is not in 'abc'.")),
    param("aAaA", "Aa", 1, id="case-sensitive", marks=hint("'A' and 'a' differ; only A at index 1 then a at index 2 works.")),
    param("abc", "abc", 1, id="identical", marks=hint("Equal strings have exactly one selection.")),
    param("a" * 1000, "a", 1000, id="max-single-target", marks=hint("Any of the 1,000 a's.")),
    param("a" * 1000, "a" * 1000, 1, id="max-equal", marks=hint("1,000 x 1,000 table with one selection.")),
    param("a" * 1000, "b" * 1000, 0, id="max-no-match", marks=hint("No 'b' in s.")),
    param("a" * 33, "a" * 16, comb(33, 16), id="large-count", marks=hint("C(33, 16) = 1,166,803,110. Recursion without memo is too slow.")),
])
def test_examples_and_boundaries(s, t, expected):
    """Examples and edge cases: the two LeetCode examples plus t longer than s, order and case checks,
    1,000-character strings, and a count over a billion.

    - dp[i][0] = 1 (the empty target matches once). Starting it at 0 makes every count 0.
    - dp[i][j] = dp[i - 1][j], plus dp[i - 1][j - 1] when s[i - 1] == t[j - 1]. Count 'skip' every time, not only on a mismatch.
    - With a 1D table, loop j from len(t) down to 1 so each character of s is used once.
    - Recursion without memo is exponential; the table is O(len(s) * len(t)).
    """
    assert Solution().numDistinct(s, t) == expected


def count_index_selections(s, t):
    return sum("".join(s[i] for i in selected) == t
               for selected in combinations(range(len(s)), len(t)))


def test_short_strings_by_index_subsets():
    """Brute-force check: 150 seeded random pairs over 'a', 'b', 'A' (s up to 9, t up to 5 characters),
    then every s of length 5 against every t of length 2 over 'ab', compared against counting index
    selections that spell t. The Message line shows (s, t).

    - Too high usually means a character of s was used twice; loop j downward in the 1D version.
    - Too low usually means the skip term dp[i - 1][j] is only added on a mismatch.
    """
    rng = Random(115)
    solver = Solution()
    for _ in range(150):
        s = "".join(rng.choice("abA") for _ in range(rng.randint(1, 9)))
        t = "".join(rng.choice("abA") for _ in range(rng.randint(1, 5)))
        assert solver.numDistinct(s, t) == count_index_selections(s, t), (s, t)
    for source in product("ab", repeat=5):
        s = "".join(source)
        for target in product("ab", repeat=2):
            t = "".join(target)
            assert solver.numDistinct(s, t) == count_index_selections(s, t), (s, t)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
