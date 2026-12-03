import pytest

from problem import Solution


@pytest.mark.parametrize(('nums', 'expected'), [
    ([3, 4, 5, 1, 2], 1), ([4, 5, 6, 7, 0, 1, 2], 0),
    ([11, 13, 15, 17], 11), ([1], 1), ([2, 1], 1),
    ([-5000, 5000], -5000), ([5000, -5000], -5000),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().findMin(nums[:]) == expected


def test_every_rotation():
    for size in range(1, 70):
        ordered = list(range(-size, size, 2))
        for pivot in range(size):
            nums = ordered[pivot:] + ordered[:pivot]
            assert Solution().findMin(nums) == ordered[0]


def test_maximum_length():
    ordered = list(range(-2500, 2500))
    for pivot in [0, 1, 2500, 4999]:
        assert Solution().findMin(ordered[pivot:] + ordered[:pivot]) == -2500


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
