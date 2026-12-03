from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([1,5,11,5], True), ([1,2,3,5], False), ([1], False),
    ([100], False), ([1,1], True), ([1,2,5], False),
    ([2,2,3,5], False), ([3,3,3,3], True), ([1,99,100], True),
    ([100] * 200, True), ([100] * 199, False), ([1] * 200, True),
])
def test_examples_and_single_use(nums, expected):
    assert Solution().canPartition(nums[:]) is expected


@pytest.mark.parametrize("seed", range(120))
def test_subsets_oracle(seed):
    rng = Random(seed)
    nums = [rng.randint(1, 20) for _ in range(rng.randint(1, 10))]
    total = sum(nums)
    expected = any(
        2 * sum(x for i, x in enumerate(nums) if mask >> i & 1) == total
        for mask in range(1 << len(nums))
    )
    assert Solution().canPartition(nums) is expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
