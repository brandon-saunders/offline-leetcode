import pytest

from problem import Solution


@pytest.mark.parametrize(('nums', 'target', 'expected'), [
    ([-1, 0, 3, 5, 9, 12], 9, 4), ([-1, 0, 3, 5, 9, 12], 2, -1),
    ([5], 5, 0), ([5], 4, -1), ([5], 6, -1),
    ([1, 3], 1, 0), ([1, 3], 3, 1), ([1, 3], 2, -1),
    ([-9999, 9999], -9999, 0), ([-9999, 9999], 9999, 1),
])
def test_examples_and_boundaries(nums, target, expected):
    assert Solution().search(nums[:], target) == expected


def test_every_target_in_and_around_small_arrays():
    for size in range(1, 60):
        nums = list(range(-size, size, 2))
        for target in range(-size - 1, size + 1):
            expected = nums.index(target) if target in nums else -1
            assert Solution().search(nums[:], target) == expected


def test_maximum_length():
    nums = list(range(-9999, 10000, 2))
    for target, expected in [(-9999, 0), (9999, 9999), (0, -1), (1, 5000)]:
        assert Solution().search(nums[:], target) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
