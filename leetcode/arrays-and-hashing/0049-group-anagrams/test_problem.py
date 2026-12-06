from collections import Counter
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def normalize(groups):
    return sorted(tuple(sorted(group)) for group in groups)


@pytest.mark.parametrize(("words", "expected"), [
    param(["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]], id="example-1"),
    param([""], [[""]], id="example-2"), param(["a"], [["a"]], id="example-3"),
    param(["", "", "a"], [["", ""], ["a"]], id="two-empty-strings",
          marks=hint("Both empty strings share one group; the empty string needs a valid key too.")),
    param(["ab", "abb", "bba", "ab", "ba"], [["ab", "ab", "ba"], ["abb", "bba"]], id="same-letters-different-counts",
          marks=hint("\"ab\" and \"abb\" use the same letters but different counts, so they are separate groups; the repeated \"ab\" is kept twice.")),
    param(["a" * 100, "a" * 99 + "b", "b" + "a" * 99], [["a" * 100], ["a" * 99 + "b", "b" + "a" * 99]], id="max-length-strings",
          marks=hint("100-letter strings that differ in one letter; a key that caps counts or uses only the first letters merges them.")),
])
def test_examples_and_multiplicities(words, expected):
    """Examples and edge cases: the three LeetCode examples plus repeated empty strings, words with the
    same letters but different counts, and 100-letter strings.
    Group order and order inside groups do not matter.

    - Key each word by tuple(sorted(word)) or a 26-count tuple; a set of letters merges "ab" with "abb".
    - Keep duplicate words; every input word must appear in exactly one group.
    - Dict keys must be hashable: use a tuple or a string, not a list.
    """
    assert normalize(Solution().groupAnagrams(words[:])) == normalize(expected)


def test_generated_groups():
    """Brute-force check: 120 random lists of 1-49 words over "abcd" (length 0-9), checked by property:
    every word appears once overall, each group shares one sorted-letters key, and no two groups share a key.
    The Message line shows the word list.

    - If the word counts differ, a word was dropped, deduplicated, or added to two groups.
    - If two groups share a key, the grouping key is not canonical; sort the letters or count them.
    - Do not return empty groups.
    """
    rng = Random(49)
    for _ in range(120):
        words = ["".join(rng.choice("abcd") for _ in range(rng.randrange(10)))
                 for _ in range(rng.randrange(1, 50))]
        result = Solution().groupAnagrams(words[:])
        assert Counter(w for group in result for w in group) == Counter(words), repr(words)
        signatures = []
        for group in result:
            assert group, repr(words)
            key = tuple(sorted(group[0]))
            assert all(tuple(sorted(w)) == key for w in group), repr(words)
            signatures.append(key)
        assert len(signatures) == len(set(signatures)), repr(words)


def test_maximum_number_of_strings():
    """Performance: 10,000 words (the limit), 5000 "ab" and 5000 "ba", which all form one group.

    - A hash map from key to list is O(n * k) and passes; comparing every pair of words is O(n^2), 10^8 here.
    - All 10,000 words, duplicates included, must land in the single group.
    """
    words = ["ab"] * 5000 + ["ba"] * 5000
    result = Solution().groupAnagrams(words)
    assert len(result) == 1
    assert Counter(result[0]) == Counter(words)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
