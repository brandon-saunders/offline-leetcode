import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize("n,expected", [
    param(19, True, id="example-1"),
    param(2, False, id="example-2"),
    param(1, True, id="one"),
    param(7, True, id="seven"),
    param(10, True, id="ten"),
    param(1000000000, True, id="power-of-ten"),
    param(4, False, id="cycle-start-4"),
    param(16, False, id="cycle-16"),
    param(37, False, id="cycle-37"),
    param(58, False, id="cycle-58"),
    param(89, False, id="cycle-89"),
    param(145, False, id="cycle-145"),
    param(42, False, id="cycle-42"),
    param(20, False, id="cycle-20"),
    param(2147483647, False, id="max-int"),
    param(1111111, True, id="seven-ones"),
])
def test_examples_and_cycles(n, expected):
    """Examples and edge cases: the two LeetCode examples plus every number on the unhappy cycle
    4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20, a few happy numbers, and the 32-bit maximum.
    The result must be the bool True or False."""
    check(lambda: Solution().isHappy(n), expected, inputs={"n": n})


def test_small_values_against_history_model():
    """Brute-force check: every n from 1 to 2000, compared against stepping with a seen-set until the
    value hits 1 or repeats."""
    solver = Solution()
    for n in range(1,2001):
        current, seen = n, set()
        while current != 1 and current not in seen:
            seen.add(current)
            current = sum(int(digit)**2 for digit in str(current))
        check(lambda: solver.isHappy(n), current == 1, inputs={"n": n})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
