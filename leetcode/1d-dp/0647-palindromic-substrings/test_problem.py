from itertools import product
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("s", "expected"), [
    ("abc", 3), ("aaa", 6), ("a", 1), ("aa", 3), ("ab", 2),
    ("abba", 6), ("ababa", 9), ("abcba", 7),
    ("abcdefghijklmnopqrstuvwxyz", 26), ("a" * 1000, 500500),
])
def test_examples_and_centers(s, expected):
    assert Solution().countSubstrings(s) == expected


def brute_count(s):
    return sum(s[left:right] == s[left:right][::-1]
               for left in range(len(s)) for right in range(left + 1, len(s) + 1))


@pytest.mark.parametrize("length", range(1, 9))
def test_binary_strings(length):
    for letters in product("ab", repeat=length):
        s = "".join(letters)
        assert Solution().countSubstrings(s) == brute_count(s), s


@pytest.mark.parametrize("seed", range(80))
def test_generated_substrings(seed):
    rng = Random(seed)
    s = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 30)))
    assert Solution().countSubstrings(s) == brute_count(s)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
