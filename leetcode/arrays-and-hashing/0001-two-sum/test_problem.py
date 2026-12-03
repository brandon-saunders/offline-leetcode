from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "target"), [
    ([2, 7, 11, 15], 9), ([3, 2, 4], 6), ([3, 3], 6),
    ([0, 4, 3, 0], 0), ([-3, 4, 3, 90], 0),
    ([-10**9, 10**9], 0), ([3, 2, 5], 7),
])
def test_examples_and_boundaries(nums, target):
    check(nums, target)


def check(nums, target):
    result = Solution().twoSum(nums[:], target)
    assert len(result) == 2
    a, b = result
    assert isinstance(a, int) and isinstance(b, int)
    assert 0 <= a < len(nums) and 0 <= b < len(nums)
    assert a != b
    assert nums[a] + nums[b] == target


def test_deterministic_unique_pairs():
    rng = Random(1)
    checked = 0
    while checked < 120:
        nums = [rng.randrange(-30, 31) for _ in range(rng.randrange(2, 14))]
        a, b = rng.sample(range(len(nums)), 2)
        target = nums[a] + nums[b]
        pairs = [(i, j) for i in range(len(nums)) for j in range(i + 1, len(nums))
                 if nums[i] + nums[j] == target]
        if len(pairs) == 1:
            check(nums, target)
            checked += 1


def test_maximum_length():
    check(list(range(1, 10000)) + [-10**9], -10**9 + 9999)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
