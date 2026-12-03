from collections import Counter
from copy import deepcopy
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("args", "expected"), [(('ADOBECODEBANC', 'ABC'), 'BANC'), (('a', 'a'), 'a'), (('a', 'aa'), ''), (('aa', 'aa'), 'aa'), (('aAbBc', 'ABC'), ''), (('bbaa', 'aba'), 'baa'), (('ab', 'b'), 'b'), (('acbbaca', 'aba'), 'baca')])
def test_examples_and_boundaries(args, expected):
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
    rng = Random(seed)
    while True:
        args = ("".join(rng.choice("abAB") for _ in range(rng.randint(1, 10))),
                "".join(rng.choice("abAB") for _ in range(rng.randint(1, 5))))
        answers = optimal_windows(*args)
        if len(answers) == 1:
            break
    expected = next(iter(answers))
    result = Solution().minWindow(*deepcopy(args))
    assert result == expected


def test_large_structure():
    assert Solution().minWindow("x" * 99_998 + "AB", "AB") == "AB"


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
