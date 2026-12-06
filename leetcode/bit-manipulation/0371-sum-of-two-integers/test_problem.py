import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        param(1, 2, 3, id="example-1"),
        param(2, 3, 5, id="example-2"),
        param(0, 0, 0, id="zeros"),
        param(-1, 1, 0, id="cancel-to-zero"),
        param(-1, -1, -2, id="both-minus-one"),
        param(-1000, -1000, -2000, id="both-negative"),
        param(1000, 1000, 2000, id="both-positive-max"),
        param(-1000, 1000, 0, id="opposites"),
        param(511, 1, 512, id="carry-chain"),
        param(1000, -1, 999, id="minus-one"),
        param(-999, 1, -998, id="negative-plus-one"),
    ],
)
def test_examples_and_carries(a, b, expected):
    """Examples and edge cases: the two LeetCode examples plus zeros, carry chains, and mixed-sign sums in
    [-2000, 2000]."""
    check(lambda: Solution().getSum(a, b), expected, inputs={"a": a, "b": b})


def test_small_and_seeded_sums():
    """Brute-force check: every pair in [-25, 25] plus 500 random pairs in [-1000, 1000], compared against
    a + b."""
    rng = random.Random(371)
    cases = [(a, b) for a in range(-25, 26) for b in range(-25, 26)]
    cases += [(rng.randint(-1000, 1000), rng.randint(-1000, 1000)) for _ in range(500)]
    solve = Solution().getSum
    for a, b in cases:
        check(lambda: solve(a, b), a + b, inputs={"a": a, "b": b})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
