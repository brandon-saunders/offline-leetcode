from itertools import combinations, product
from math import comb
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("s", "t", "expected"), [
    param("rabbbit", "rabbit", 3, id="example-1"),
    param("babgbag", "bag", 5, id="example-2"),
    param("a", "a", 1, id="single-match"),
    param("a", "b", 0, id="single-miss"),
    param("a", "aa", 0, id="t-longer"),
    param("aa", "aa", 1, id="equal-strings"),
    param("aaaaa", "aa", 10, id="choose-two"),
    param("abc", "acb", 0, id="order-matters"),
    param("aAaA", "Aa", 1, id="case-sensitive"),
    param("abc", "abc", 1, id="identical"),
    param("a" * 1000, "a", 1000, id="max-single-target"),
    param("a" * 1000, "a" * 1000, 1, id="max-equal"),
    param("a" * 1000, "b" * 1000, 0, id="max-no-match"),
    param("a" * 33, "a" * 16, comb(33, 16), id="large-count"),
])
def test_examples_and_boundaries(s, t, expected):
    """Examples and edge cases: the two LeetCode examples plus t longer than s, order and case checks,
    1,000-character strings, and a count over a billion."""
    check(lambda: Solution().numDistinct(s, t), expected, inputs={"s": s, "t": t})


def count_index_selections(s, t):
    return sum("".join(s[i] for i in selected) == t
               for selected in combinations(range(len(s)), len(t)))


def test_short_strings_by_index_subsets():
    """Brute-force check: 150 seeded random pairs over 'a', 'b', 'A' (s up to 9, t up to 5 characters),
    then every s of length 5 against every t of length 2 over 'ab', compared against counting index
    selections that spell t."""
    rng = Random(115)
    solver = Solution()
    for _ in range(150):
        s = "".join(rng.choice("abA") for _ in range(rng.randint(1, 9)))
        t = "".join(rng.choice("abA") for _ in range(rng.randint(1, 5)))
        check(lambda: solver.numDistinct(s, t), count_index_selections(s, t), inputs={"s": s, "t": t})
    for source in product("ab", repeat=5):
        s = "".join(source)
        for target in product("ab", repeat=2):
            t = "".join(target)
            check(lambda: solver.numDistinct(s, t), count_index_selections(s, t), inputs={"s": s, "t": t})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
