from collections import Counter
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def normalize(groups):
    return sorted(tuple(sorted(group)) for group in groups)


@pytest.mark.parametrize(("words", "expected"), [
    param(["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]], id="example-1"),
    param([""], [[""]], id="example-2"), param(["a"], [["a"]], id="example-3"),
    param(["", "", "a"], [["", ""], ["a"]], id="two-empty-strings"),
    param(["ab", "abb", "bba", "ab", "ba"], [["ab", "ab", "ba"], ["abb", "bba"]], id="same-letters-different-counts"),
    param(["a" * 100, "a" * 99 + "b", "b" + "a" * 99], [["a" * 100], ["a" * 99 + "b", "b" + "a" * 99]], id="max-length-strings"),
])
def test_examples_and_multiplicities(words, expected):
    """Examples and edge cases: the three LeetCode examples plus repeated empty strings, words with the
    same letters but different counts, and 100-letter strings.
    Group order and order inside groups do not matter."""
    check(lambda: Solution().groupAnagrams(words[:]), expected, inputs={"strs": words},
          valid=lambda result: normalize(result) == normalize(expected),
          note="groups in any order, words in any order inside a group")


def group_by_key(words):
    groups = {}
    for word in words:
        groups.setdefault(tuple(sorted(word)), []).append(word)
    return list(groups.values())


def check_grouping(words):
    def valid(result):
        assert Counter(w for group in result for w in group) == Counter(words), \
            "the words across all groups do not match the input words (one was dropped, repeated, or added)"
        signatures = []
        for index, group in enumerate(result):
            assert group, f"group {index} is empty"
            key = tuple(sorted(group[0]))
            assert all(tuple(sorted(w)) == key for w in group), f"group {index} holds words that are not anagrams"
            signatures.append(key)
        assert len(signatures) == len(set(signatures)), "two groups hold anagrams of each other"
        return True

    check(lambda: Solution().groupAnagrams(words[:]), group_by_key(words), inputs={"strs": words},
          valid=valid, note="groups in any order, words in any order inside a group")


def test_generated_groups():
    """Brute-force check: 120 random lists of 1-49 words over "abcd" (length 0-9), checked by property:
    every word appears once overall, each group shares one sorted-letters key, and no two groups share a key."""
    rng = Random(49)
    for _ in range(120):
        words = ["".join(rng.choice("abcd") for _ in range(rng.randrange(10)))
                 for _ in range(rng.randrange(1, 50))]
        check_grouping(words)


def test_maximum_number_of_strings():
    """Performance: 10,000 words (the limit), 5000 "ab" and 5000 "ba", which all form one group."""
    words = ["ab"] * 5000 + ["ba"] * 5000

    def valid(result):
        assert len(result) == 1, f"expected 1 group, got {len(result)}"
        assert Counter(result[0]) == Counter(words), "the group does not hold exactly the 10,000 input words"
        return True

    check(lambda: Solution().groupAnagrams(words), [words], inputs={"strs": words}, valid=valid,
          note="words in any order inside the group")


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
