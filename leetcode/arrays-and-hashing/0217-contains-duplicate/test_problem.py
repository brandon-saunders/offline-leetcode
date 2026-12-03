from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([1, 2, 3, 1], True), ([1, 2, 3, 4], False),
    ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    ([0], False), ([0, 0], True), ([-1, 2, -1], True),
    ([-10**9, 0, 10**9], False), ([1, 2], False),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().containsDuplicate(nums[:]) is expected


def test_generated_against_pairs():
    rng = Random(217)
    for _ in range(200):
        nums = [rng.randrange(-50, 51) for _ in range(rng.randrange(1, 50))]
        expected = any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i))
        assert Solution().containsDuplicate(nums) is expected


def test_maximum_length():
    assert Solution().containsDuplicate(list(range(100000))) is False
    assert Solution().containsDuplicate(list(range(99999)) + [0]) is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
