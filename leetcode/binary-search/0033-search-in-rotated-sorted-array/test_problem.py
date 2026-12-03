import pytest

from problem import Solution


@pytest.mark.parametrize(('nums', 'target', 'expected'), [
    ([4, 5, 6, 7, 0, 1, 2], 0, 4), ([4, 5, 6, 7, 0, 1, 2], 3, -1),
    ([1], 0, -1), ([1], 1, 0), ([2, 1], 1, 1), ([2, 1], 2, 0),
    ([-10000, 10000], -10000, 0),
])
def test_examples_and_boundaries(nums, target, expected):
    assert Solution().search(nums[:], target) == expected


def test_every_rotation_and_target():
    for size in range(1, 31):
        ordered = list(range(-size, size, 2))
        for pivot in range(size):
            nums = ordered[pivot:] + ordered[:pivot]
            for target in range(-size - 1, size + 1):
                expected = nums.index(target) if target in nums else -1
                assert Solution().search(nums[:], target) == expected


def test_maximum_length():
    nums = list(range(-2500, 2500))
    nums = nums[4999:] + nums[:4999]
    for target in [-10000, -2500, 0, 2499, 10000]:
        expected = nums.index(target) if target in nums else -1
        assert Solution().search(nums[:], target) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
