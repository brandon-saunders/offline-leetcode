from collections import Counter
from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("args", "expected"), [
    param(('ADOBECODEBANC', 'ABC'), 'BANC', id="example-1"),
    param(('a', 'a'), 'a', id="example-2"),
    param(('a', 'aa'), '', id="example-3"),
    param(('aa', 'aa'), 'aa', id="whole-string", marks=hint("t needs two 'a's and s has exactly two, so the whole string is the answer.")),
    param(('aAbBc', 'ABC'), '', id="case-sensitive", marks=hint("Upper and lower case differ: s has only one each of 'A', 'B' and no 'C', so the answer is ''.")),
    param(('bbaa', 'aba'), 'baa', id="duplicates-in-t", marks=hint("t needs two 'a's and one 'b'; 'baa' is the shortest window holding both 'a's.")),
    param(('ab', 'b'), 'b', id="answer-at-end", marks=hint("The only 'b' is the last character, so the window is just 'b'.")),
    param(('acbbaca', 'aba'), 'baca', id="shrink-past-duplicates", marks=hint("The first full window is 'acbba'; shrinking must stop at a needed 'a' and the best window 'baca' appears later.")),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the three LeetCode examples plus t covering all of s, case-sensitive
    letters, duplicates in t, an answer at the end of s, and a window that must shrink past extra letters.

    - Count what t needs with a Counter and track how many characters are still missing. Decrease missing only when the count for s[right] was still above 0.
    - When missing hits 0, move left forward while the window stays valid, and record the window before it becomes invalid.
    - Return '' when no window ever covered t. Start the best length at infinity; starting at len(s) with < misses a whole-string answer like ('aa', 'aa').
    """
    result = Solution().minWindow(*deepcopy(args))
    assert result == expected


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
    'B', each with exactly one shortest window, compared against checking every substring. The failure
    line shows (s, t).

    - Repeated letters in t need repeated letters in the window. A set of needed letters gives windows that are too short.
    - Upper and lower case are different letters; do not lowercase anything.
    - Check < versus <= when you update the best window, and that left moves forward until the window is no longer valid.
    """
    rng = Random(seed)
    while True:
        args = ("".join(rng.choice("abAB") for _ in range(rng.randint(1, 10))),
                "".join(rng.choice("abAB") for _ in range(rng.randint(1, 5))))
        answers = optimal_windows(*args)
        if len(answers) == 1:
            break
    expected = next(iter(answers))
    result = Solution().minWindow(*deepcopy(args))
    assert result == expected, repr(args)


def test_large_structure():
    """Performance: 99,998 'x's followed by 'AB', with t = 'AB'; the answer is 'AB'.

    - Checking every substring, or rebuilding a Counter for each window, is O(n^2) or worse here. Each pointer should move forward at most n times.
    - Slicing s for every candidate window is O(n) each time; save the start and length and slice once at the end.
    """
    assert Solution().minWindow("x" * 99_998 + "AB", "AB") == "AB"


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
