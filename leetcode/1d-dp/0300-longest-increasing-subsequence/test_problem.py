from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([10, 9, 2, 5, 3, 7, 101, 18], 4), ([0, 1, 0, 3, 2, 3], 4),
    ([7, 7, 7, 7, 7, 7, 7], 1), ([0], 1), ([2, 2, 3], 2),
    ([3, 1, 2], 2), ([4, 10, 4, 3, 8, 9], 3), ([-3, -1, -2, 0], 3),
    ([-10000, 10000], 2), (list(range(2500)), 2500),
    (list(range(2500, 0, -1)), 1), ([1] * 2500, 1),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().lengthOfLIS(nums) == expected


def enumerate_subsequences(nums):
    best = 0
    for mask in range(1 << len(nums)):
        chosen = [value for i, value in enumerate(nums) if mask & (1 << i)]
        if all(a < b for a, b in zip(chosen, chosen[1:])):
            best = max(best, len(chosen))
    return best


def test_short_arrays_against_subsequence_enumeration():
    solver = Solution()
    for size in range(1, 7):
        for values in product((-1, 0, 1), repeat=size):
            nums = list(values)
            assert solver.lengthOfLIS(nums) == enumerate_subsequences(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
