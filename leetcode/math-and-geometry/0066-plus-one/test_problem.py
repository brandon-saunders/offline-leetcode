import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize("digits,expected", [
    param([1,2,3], [1,2,4], id="example-1"),
    param([4,3,2,1], [4,3,2,2], id="example-2"),
    param([9], [1,0], id="example-3"),
    param([0], [1], id="zero"),
    param([1,2,9,9], [1,3,0,0], id="trailing-nines"),
    param([9,0,0], [9,0,1], id="leading-nine-only"),
    param([9]*100, [1]+[0]*100, id="hundred-nines"),
    param([1]+[0]*99, [1]+[0]*98+[1], id="hundred-digits-no-carry"),
])
def test_examples_and_carries(digits, expected):
    """Examples and edge cases: the three LeetCode examples plus a lone 0, trailing nines, and
    100-digit inputs with and without a full carry."""
    check(lambda: Solution().plusOne(digits[:]), expected, inputs={"digits": digits})


def test_small_values():
    """Brute-force check: every number from 0 to 1999 as a digit list, compared against the digits of
    number + 1."""
    solver = Solution()
    for number in range(2000):
        digits = list(map(int,str(number)))
        check(lambda: solver.plusOne(digits), list(map(int,str(number+1))), inputs={"digits": digits})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
