from itertools import product
from random import Random

from problem import WordDictionary
from testinfo import run_ops


def test_example():
    """Examples: the LeetCode sequence. Add "bad", "dad", "mad", then search "pad" (False), "bad" (True),
    ".ad" (True), and "b.." (True)."""
    run_ops(
        WordDictionary,
        ["WordDictionary", "addWord", "addWord", "addWord", "search", "search", "search", "search"],
        [[], ["bad"], ["dad"], ["mad"], ["pad"], ["bad"], [".ad"], ["b.."]],
        [None, None, None, None, False, True, True, True],
    )


def test_length_terminal_and_branching():
    """Edge cases: "." and "a" on an empty dictionary, then words a, ab, abcd, axyd, z (abcd added twice)
    with patterns that test word length, end-of-word flags, and wildcard branching."""
    ops = ["WordDictionary", "search", "search"]
    args = [[], ["."], ["a"]]
    expected = [None, False, False]
    for word in ["a", "ab", "abcd", "axyd", "z", "abcd"]:
        ops.append("addWord"), args.append([word]), expected.append(None)
    answers = {"a": True, ".": True, "..": True, "a.": True, "ab.": False,
               "a..d": True, "a..z": False, "ab..": True, "ab": True,
               "abc": False, "abcde": False, "z.": False, "x": False}
    for pattern, answer in answers.items():
        ops.append("search"), args.append([pattern]), expected.append(answer)
    run_ops(WordDictionary, ops, args, expected)
    run_ops(WordDictionary, ["WordDictionary", "search"], [[], ["a"]], [None, False])


def test_maximum_length_and_two_dots():
    """Edge case: one 25-character word ("a" * 24 + "z") with patterns that put dots at the first and last
    positions, a pattern that differs only in the last letter, and the 24-character prefix."""
    word = "a" * 24 + "z"
    run_ops(
        WordDictionary,
        ["WordDictionary", "addWord", "search", "search", "search", "search"],
        [[], [word], [word], ["." + "a" * 23 + "."], ["." + "a" * 23 + "a"], [word[:-1]]],
        [None, None, True, True, False, False],
    )


def test_generated_patterns_against_direct_matching():
    """Brute-force check: 80 random words over {a, b} of length 1-5 (seed 211) added one at a time, each
    followed by 20 patterns with up to 2 dots, compared against direct matching on every stored word of
    the same length."""
    rng = Random(211)
    stored = set()
    universe = ["".join(chars) for size in range(1, 6) for chars in product("ab", repeat=size)]
    ops, args, expected = ["WordDictionary"], [[]], [None]
    for _ in range(80):
        word = rng.choice(universe)
        ops.append("addWord"), args.append([word]), expected.append(None)
        stored.add(word)
        for _ in range(20):
            pattern = list(rng.choice(universe))
            for index in rng.sample(range(len(pattern)), rng.randrange(min(2, len(pattern)) + 1)):
                pattern[index] = "."
            pattern = "".join(pattern)
            answer = any(len(word) == len(pattern) and
                         all(p == "." or p == c for p, c in zip(pattern, word))
                         for word in stored)
            ops.append("search"), args.append([pattern]), expected.append(answer)
    run_ops(WordDictionary, ops, args, expected)


def test_operation_limit():
    """Performance: 5,000 rounds of addWord "z" and search ".", 10,000 calls in total (the maximum)."""
    ops = ["WordDictionary"] + ["addWord", "search"] * 5_000
    args = [[]] + [["z"], ["."]] * 5_000
    expected = [None] + [None, True] * 5_000
    run_ops(WordDictionary, ops, args, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
