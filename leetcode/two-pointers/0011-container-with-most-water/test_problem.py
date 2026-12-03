from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("height", "expected"), [
    ([1,8,6,2,5,4,8,3,7], 49),
    ([1,1], 1),
    ([0,0], 0),
    ([0,10_000], 0),
    ([5,0,0,0,5], 20),
    ([1,2,3,4,5], 6),
    ([5,4,3,2,1], 6),
    ([2,100,100,2], 100),
    ([5,1,6,1,5], 20),
])
def test_examples_and_boundaries(height, expected):
    assert Solution().maxArea(height[:]) == expected


@pytest.mark.parametrize("seed", range(100))
def test_pairs_oracle(seed):
    rng = Random(seed)
    height = [rng.randrange(12) for _ in range(rng.randint(2, 20))]
    expected = max((j-i) * min(height[i], height[j])
                   for i in range(len(height)) for j in range(i+1, len(height)))
    assert Solution().maxArea(height) == expected


def test_maximum_length_and_height():
    assert Solution().maxArea([10_000] * 100_000) == 999_990_000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
