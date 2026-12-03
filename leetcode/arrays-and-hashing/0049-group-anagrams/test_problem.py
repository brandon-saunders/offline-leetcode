from collections import Counter
from random import Random

import pytest

from problem import Solution


def normalize(groups):
    return sorted(tuple(sorted(group)) for group in groups)


@pytest.mark.parametrize(("words", "expected"), [
    (["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
    ([""], [[""]]), (["a"], [["a"]]),
    (["", "", "a"], [["", ""], ["a"]]),
    (["ab", "abb", "bba", "ab", "ba"], [["ab", "ab", "ba"], ["abb", "bba"]]),
    (["a" * 100, "a" * 99 + "b", "b" + "a" * 99], [["a" * 100], ["a" * 99 + "b", "b" + "a" * 99]]),
])
def test_examples_and_multiplicities(words, expected):
    assert normalize(Solution().groupAnagrams(words[:])) == normalize(expected)


def test_generated_groups():
    rng = Random(49)
    for _ in range(120):
        words = ["".join(rng.choice("abcd") for _ in range(rng.randrange(10)))
                 for _ in range(rng.randrange(1, 50))]
        result = Solution().groupAnagrams(words[:])
        assert Counter(w for group in result for w in group) == Counter(words)
        signatures = []
        for group in result:
            assert group
            key = tuple(sorted(group[0]))
            assert all(tuple(sorted(w)) == key for w in group)
            signatures.append(key)
        assert len(signatures) == len(set(signatures))


def test_maximum_number_of_strings():
    words = ["ab"] * 5000 + ["ba"] * 5000
    result = Solution().groupAnagrams(words)
    assert len(result) == 1
    assert Counter(result[0]) == Counter(words)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
