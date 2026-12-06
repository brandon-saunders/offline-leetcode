from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3, 1], True, id="example-1"), param([1, 2, 3, 4], False, id="example-2"),
    param([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True, id="example-3"),
    param([0], False, id="single", marks=hint("One element cannot repeat.")),
    param([0, 0], True, id="two-zeros", marks=hint("0 is falsy; a check like `if seen.get(x)` misses a repeated 0.")),
    param([-1, 2, -1], True, id="negative-repeat", marks=hint("The repeat is a negative number, so a list indexed by value does not work.")),
    param([-10**9, 0, 10**9], False, id="extreme-distinct", marks=hint("Distinct values at both limits.")),
    param([1, 2], False, id="two-distinct", marks=hint("Two different values: False.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus one element, two zeros, a negative
    repeat, extreme values, and two distinct values. The result must be the bool True or False.

    - Check `value in seen` before adding value; adding first makes every value look like a repeat.
    - Return False only after the loop ends, and return a bool, not the repeated value or None.
    - A set handles negatives and large values; an array indexed by value does not.
    """
    assert Solution().containsDuplicate(nums[:]) is expected


def test_generated_against_pairs():
    """Brute-force check: 200 random lists of 1-49 values from -50 to 50, compared against checking every
    pair. The Message line shows the list.

    - Comparing only neighbors misses repeats unless the list is sorted first.
    - len(set(nums)) != len(nums) works; returning len(nums) - len(set(nums)) gives an int, not a bool.
    """
    rng = Random(217)
    for _ in range(200):
        nums = [rng.randrange(-50, 51) for _ in range(rng.randrange(1, 50))]
        expected = any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i))
        assert Solution().containsDuplicate(nums) is expected, repr(nums)


def test_maximum_length():
    """Performance: 100,000 distinct values (False), then 0..99,998 plus a second 0 at the end (True).

    - A set is O(n) and sorting is O(n log n); both pass. Checking every pair is O(n^2), 5 * 10^9 here.
    - `value in some_list` is O(n) per check; keep seen values in a set.
    """
    assert Solution().containsDuplicate(list(range(100000))) is False
    assert Solution().containsDuplicate(list(range(99999)) + [0]) is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
