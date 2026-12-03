from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(('triplets', 'target', 'expected'), [
    ([[2,5,3],[1,8,4],[1,7,5]], [2,7,5], True),
    ([[3,4,5],[4,5,6]], [3,2,5], False),
    ([[2,5,3],[2,3,4],[1,2,5],[5,2,3]], [5,5,5], True),
    ([[1,1,1]], [1,1,1], True), ([[1,1,1]], [2,2,2], False),
    ([[2,3,1],[3,2,1],[1,1,2]], [2,2,2], False),
    ([[2,1,1],[1,2,1],[1,1,2]], [2,2,2], True),
    ([[1000,1000,1000],[1,1,1]], [1,1,1], True),
    ([[999,999,999]] * 100000, [1000,1000,1000], False),
])
def test_examples_and_boundaries(triplets, target, expected):
    assert Solution().mergeTriplets([t[:] for t in triplets], target[:]) is expected


@pytest.mark.parametrize('seed', range(160))
def test_against_all_nonempty_subsets(seed):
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
    assert Solution().mergeTriplets([t[:] for t in triplets], target[:]) is expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
