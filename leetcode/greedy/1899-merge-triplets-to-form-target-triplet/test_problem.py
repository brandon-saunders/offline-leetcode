from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('triplets', 'target', 'expected'), [
    param([[2,5,3],[1,8,4],[1,7,5]], [2,7,5], True, id="example-1"),
    param([[3,4,5],[4,5,6]], [3,2,5], False, id="example-2"),
    param([[2,5,3],[2,3,4],[1,2,5],[5,2,3]], [5,5,5], True, id="example-3"),
    param([[1,1,1]], [1,1,1], True, id="single-exact"),
    param([[1,1,1]], [2,2,2], False, id="single-too-small"),
    param([[2,3,1],[3,2,1],[1,1,2]], [2,2,2], False, id="overshoot-blocks"),
    param([[2,1,1],[1,2,1],[1,1,2]], [2,2,2], True, id="one-slot-each"),
    param([[1000,1000,1000],[1,1,1]], [1,1,1], True, id="skip-large"),
    param([[999,999,999]] * 100000, [1000,1000,1000], False, id="100000-too-small"),
])
def test_examples_and_boundaries(triplets, target, expected):
    """Examples and edge cases: the three LeetCode examples plus a single triplet, triplets that overshoot
    the target, slots supplied by different triplets, and 100,000 triplets. The result must be a bool."""
    check(lambda: Solution().mergeTriplets([t[:] for t in triplets], target[:]), expected,
          inputs={"triplets": triplets, "target": target})


@pytest.mark.parametrize('seed', range(160))
def test_against_all_nonempty_subsets(seed):
    """Brute-force check: 160 random sets of 1-8 triplets with values 1-4 and a random target, compared
    against merging every non-empty subset."""
    rng = Random(seed)
    triplets = [[rng.randint(1,4) for _ in range(3)] for _ in range(rng.randint(1,8))]
    target = [rng.randint(1,4) for _ in range(3)]
    expected = False
    for mask in range(1, 1 << len(triplets)):
        subset = [t for i, t in enumerate(triplets) if mask & (1 << i)]
        result = [max(t[j] for t in subset) for j in range(3)]
        if result == target:
            expected = True
            break
    check(lambda: Solution().mergeTriplets([t[:] for t in triplets], target[:]), expected,
          inputs={"triplets": triplets, "target": target})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
