import random

import pytest

from problem import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([2, 2, 1], 1),
        ([4, 1, 2, 1, 2], 4),
        ([1], 1),
        ([0], 0),
        ([-7], -7),
        ([-1, 0, -1], 0),
        ([0, -30000, 30000, 0, 30000], -30000),
    ],
)
def test_examples_and_signs(nums, expected):
    assert Solution().singleNumber(nums) == expected


def test_shuffled_pairs():
    rng = random.Random(136)
    solve = Solution().singleNumber
    for _ in range(100):
        values = rng.sample(range(-30000, 30001), rng.randint(1, 80))
        unique, *paired = values
        nums = [unique] + paired + paired
        rng.shuffle(nums)
        assert solve(nums) == unique


def test_near_maximum_length():
    nums = [30000] + list(range(-14999, 0)) * 2
    assert len(nums) == 29999
    assert Solution().singleNumber(nums) == 30000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
