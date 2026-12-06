from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("s", "words", "expected"), [
    param("leetcode", ["leet", "code"], True, id="example-1"),
    param("applepenapple", ["apple", "pen"], True, id="example-2"),
    param("catsandog", ["cats", "dog", "sand", "and", "cat"], False, id="example-3"),
    param("cars", ["car", "ca", "rs"], True, id="greedy-trap",
          marks=hint("Taking the longest prefix 'car' leaves 's'. Only 'ca' + 'rs' works, so splits must not be greedy.")),
    param("aaaaaaa", ["aaaa", "aaa"], True, id="overlapping-words",
          marks=hint("7 = 4 + 3. Greedy 'aaaa' then 'aaa' happens to work, but every split point must be tried.")),
    param("a", ["a"], True, id="single-char-match", marks=hint("The whole string is one dictionary word.")),
    param("a", ["b"], False, id="single-char-miss", marks=hint("No word matches, so the answer is False.")),
    param("ab", ["abc", "b"], False, id="word-longer-than-s",
          marks=hint("'abc' is longer than s; slicing past the end must not count as a match.")),
    param("abcd", ["ab", "bc", "cd"], True, id="skip-middle-word", marks=hint("'ab' + 'cd' works; 'bc' is a dead end.")),
    param("a" * 300, ["a" * 20], True, id="max-length-one-word", marks=hint("300 is 15 copies of a 20-letter word.")),
    param("a" * 299 + "b", ["a" * i for i in range(1, 21)], False, id="max-length-fail",
          marks=hint("The final 'b' is in no word. Backtracking without memo explodes on this input.")),
])
def test_examples_and_boundaries(s, words, expected):
    """Examples and edge cases: the three LeetCode examples plus greedy traps, words longer than s,
    and 300-character strings.

    - reachable[0] must be True (empty prefix). reachable[end] is True if some word ends at end and reachable[end - len(word)] is True.
    - Taking the longest or first matching word greedily fails 'cars'. Try every word at every split point.
    - Recursion without memo is exponential on 'a' * 299 + 'b'. Cache by start index or use the bottom-up table.
    - Return the bool True or False; the test uses `is`, so 1, 0, or None fail.
    """
    assert Solution().wordBreak(s, words) is expected


def test_maximum_dictionary_size():
    """Performance: 1,000 dictionary words (999 of length 5 plus 'z' * 20) against a 300-character
    string, once segmentable and once not.

    - Checking every word at every position is about 300 * 1,000 slice compares. Put the words in a set and try only the distinct word lengths (5 and 20).
    - The second call must return False: the final 'y' is in no word.
    - Backtracking without memo explodes on 'z' * 299 + 'y'. Mark each failed start index.
    """
    words = ["".join(chars) for chars in product("abcd", repeat=5)][:999]
    words.append("z" * 20)
    assert Solution().wordBreak("z" * 300, words) is True
    assert Solution().wordBreak("z" * 299 + "y", words) is False


def explicit_splits(s, words):
    if not s:
        return True
    return any(s.startswith(word) and explicit_splits(s[len(word):], words) for word in words)


def test_seeded_small_cases():
    """Brute-force check: 180 seeded random cases with strings of length 1-9 over 'ab' and up to 8
    words of length 1-3, compared against a recursive split. The Message line shows (s, words).

    - Run the failing (s, words) in the -d debug block and write out which prefixes are reachable.
    - Check the slice bounds: the word ending at end is s[end - len(word):end].
    - A greedy choice of one word per position misses splits that only work with a shorter or longer word.
    """
    rng = Random(139)
    pool = ["".join(chars) for size in range(1, 4) for chars in product("ab", repeat=size)]
    for _ in range(180):
        words = rng.sample(pool, rng.randrange(1, 9))
        s = "".join(rng.choice("ab") for _ in range(rng.randrange(1, 10)))
        assert Solution().wordBreak(s, words) is explicit_splits(s, words), (s, words)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
