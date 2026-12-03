from itertools import combinations, product
from math import comb
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("s", "t", "expected"), [
    ("rabbbit", "rabbit", 3), ("babgbag", "bag", 5),
    ("a", "a", 1), ("a", "b", 0), ("a", "aa", 0),
    ("aa", "aa", 1), ("aaaaa", "aa", 10), ("abc", "acb", 0),
    ("aAaA", "Aa", 1), ("abc", "abc", 1),
    ("a" * 1000, "a", 1000), ("a" * 1000, "a" * 1000, 1),
    ("a" * 1000, "b" * 1000, 0), ("a" * 33, "a" * 16, comb(33, 16)),
])
def test_examples_and_boundaries(s, t, expected):
    assert Solution().numDistinct(s, t) == expected


def count_index_selections(s, t):
    return sum("".join(s[i] for i in selected) == t
               for selected in combinations(range(len(s)), len(t)))


def test_short_strings_by_index_subsets():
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
            assert solver.numDistinct(s, t) == count_index_selections(s, t)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
