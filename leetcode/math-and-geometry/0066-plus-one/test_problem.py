import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("digits,expected", [
    param([1,2,3], [1,2,4], id="example-1"),
    param([4,3,2,1], [4,3,2,2], id="example-2"),
    param([9], [1,0], id="example-3"),
    param([0], [1], id="zero", marks=hint("0 + 1 is 1; the list stays one digit long.")),
    param([1,2,9,9], [1,3,0,0], id="trailing-nines", marks=hint("Each trailing 9 becomes 0 and the carry stops at the first digit below 9.")),
    param([9,0,0], [9,0,1], id="leading-nine-only", marks=hint("Only the last digit changes; a 9 at the front is not part of any carry.")),
    param([9]*100, [1]+[0]*100, id="hundred-nines", marks=hint("All nines: every digit becomes 0 and a new leading 1 makes the list one longer.")),
    param([1]+[0]*99, [1]+[0]*98+[1], id="hundred-digits-no-carry", marks=hint("A 100-digit number is too long to treat as a 64-bit int; only the last digit changes.")),
])
def test_examples_and_carries(digits, expected):
    """Examples and edge cases: the three LeetCode examples plus a lone 0, trailing nines, and
    100-digit inputs with and without a full carry.

    - Walk from the last digit to the first. If a digit is below 9, add 1 and return; otherwise set it to 0 and keep going.
    - When every digit was 9, the loop finishes without returning; return [1] + digits.
    - Do not stop after the first 9; the carry must keep moving left.
    """
    assert Solution().plusOne(digits[:]) == expected


def test_small_values():
    """Brute-force check: every number from 0 to 1999 as a digit list, compared against the digits of
    number + 1.

    - Numbers like 9, 99, 199, 999 and 1999 need the carry to cross several digits. 999 also needs a new leading digit.
    - Return the full digit list, not just the changed suffix, and no leading zero.
    """
    solver = Solution()
    for number in range(2000):
        digits = list(map(int,str(number)))
        assert solver.plusOne(digits) == list(map(int,str(number+1))), repr(number)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
