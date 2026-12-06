from collections import Counter
from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check

PARAMS = ('s', 't')


def check_case(args, expected):
    check(lambda: Solution().minWindow(*deepcopy(args)), expected, inputs=dict(zip(PARAMS, args)))


@pytest.mark.parametrize(("args", "expected"), [
    param(('ADOBECODEBANC', 'ABC'), 'BANC', id="example-1"),
    param(('a', 'a'), 'a', id="example-2"),
    param(('a', 'aa'), '', id="example-3"),
    param(('aa', 'aa'), 'aa', id="whole-string"),
    param(('aAbBc', 'ABC'), '', id="case-sensitive"),
    param(('bbaa', 'aba'), 'baa', id="duplicates-in-t"),
    param(('ab', 'b'), 'b', id="answer-at-end"),
    param(('acbbaca', 'aba'), 'baca', id="shrink-past-duplicates"),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the three LeetCode examples plus t covering all of s, case-sensitive
    letters, duplicates in t, an answer at the end of s, and a window that must shrink past extra letters."""
    check_case(args, expected)


def optimal_windows(s, t):
    required = Counter(t)
    candidates = [s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                  if not required - Counter(s[i:j])]
    if not candidates:
        return {""}
    length = min(map(len, candidates))
    return {x for x in candidates if len(x) == length}


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random cases with s of length 1-10 and t of length 1-5 over 'a', 'b', 'A',
    'B', each with exactly one shortest window, compared against checking every substring."""
    rng = Random(seed)
    while True:
        args = ("".join(rng.choice("abAB") for _ in range(rng.randint(1, 10))),
                "".join(rng.choice("abAB") for _ in range(rng.randint(1, 5))))
        answers = optimal_windows(*args)
        if len(answers) == 1:
            break
    expected = next(iter(answers))
    check_case(args, expected)


def test_large_structure():
    """Performance: 99,998 'x's followed by 'AB', with t = 'AB'; the answer is 'AB'."""
    check_case(("x" * 99_998 + "AB", "AB"), "AB")


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
