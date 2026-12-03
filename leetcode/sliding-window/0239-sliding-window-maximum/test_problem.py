from copy import deepcopy
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("args", "expected"), [(([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]), (([1], 1), [1]), (([5, 5, 1], 2), [5, 5]), (([9, 8, 7, 6], 2), [9, 8, 7]), (([-4, -2, -5], 2), [-2, -2]), (([3, 1, 2], 1), [3, 1, 2]), (([3, 1, 2], 3), [3])])
def test_examples_and_boundaries(args, expected):
    result = Solution().maxSlidingWindow(*deepcopy(args))
    assert result == expected


def oracle(nums, k):
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    rng = Random(seed)
    nums = [rng.randint(-10, 10) for _ in range(rng.randint(1, 30))]
    args = (nums, rng.randint(1, len(nums)))
    expected = oracle(*args)
    result = Solution().maxSlidingWindow(*deepcopy(args))
    assert result == expected


def test_large_structure():
    nums = list(range(10_000, 0, -1)) * 10
    assert Solution().maxSlidingWindow(nums, 50_000) == [10_000] * 50_001


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
