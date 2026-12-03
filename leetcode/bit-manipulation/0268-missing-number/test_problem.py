import random

import pytest

from problem import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([3, 0, 1], 2),
        ([0, 1], 2),
        ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
        ([0], 1),
        ([1], 0),
        ([1, 2, 3], 0),
    ],
)
def test_examples_and_endpoints(nums, expected):
    assert Solution().missingNumber(nums) == expected


def test_every_small_missing_value():
    rng = random.Random(268)
    solve = Solution().missingNumber
    for n in range(1, 35):
        for missing in range(n + 1):
            nums = [value for value in range(n + 1) if value != missing]
            rng.shuffle(nums)
            assert solve(nums) == missing, (n, missing)


@pytest.mark.parametrize("missing", [0, 5432, 10000])
def test_maximum_length(missing):
    nums = [value for value in range(10001) if value != missing][::-1]
    assert Solution().missingNumber(nums) == missing


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
