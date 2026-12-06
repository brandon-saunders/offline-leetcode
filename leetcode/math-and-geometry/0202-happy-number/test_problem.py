import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("n,expected", [
    param(19, True, id="example-1"),
    param(2, False, id="example-2"),
    param(1, True, id="one", marks=hint("n = 1 is already happy; return True before taking any step.")),
    param(7, True, id="seven", marks=hint("7 is the only happy single digit besides 1: 7 -> 49 -> 97 -> 130 -> 10 -> 1.")),
    param(10, True, id="ten", marks=hint("Zero digits add 0 to the sum: 10 -> 1.")),
    param(1000000000, True, id="power-of-ten", marks=hint("Ten digits, nine of them 0: one step gives 1.")),
    param(4, False, id="cycle-start-4", marks=hint("4 is on the unhappy cycle 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4.")),
    param(16, False, id="cycle-16", marks=hint("Starts inside the 8-number unhappy cycle; the loop must detect the repeat, not run forever.")),
    param(37, False, id="cycle-37", marks=hint("Starts inside the 8-number unhappy cycle.")),
    param(58, False, id="cycle-58", marks=hint("Starts inside the 8-number unhappy cycle.")),
    param(89, False, id="cycle-89", marks=hint("Starts inside the 8-number unhappy cycle.")),
    param(145, False, id="cycle-145", marks=hint("Starts inside the 8-number unhappy cycle.")),
    param(42, False, id="cycle-42", marks=hint("Starts inside the 8-number unhappy cycle.")),
    param(20, False, id="cycle-20", marks=hint("Starts inside the 8-number unhappy cycle and returns to 20 after 8 steps.")),
    param(2147483647, False, id="max-int", marks=hint("Largest 32-bit input: one step drops it to 260, then it falls into the unhappy cycle.")),
    param(1111111, True, id="seven-ones", marks=hint("Seven 1s sum to 7, which is happy.")),
])
def test_examples_and_cycles(n, expected):
    """Examples and edge cases: the two LeetCode examples plus every number on the unhappy cycle
    4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20, a few happy numbers, and the 32-bit maximum.
    The result must be the bool True or False.

    - Track seen values in a set, or use Floyd's slow/fast pointers. Without cycle detection the unhappy cases loop forever.
    - Check for 1 before checking for a repeat. With Floyd's method, return fast == 1 rather than slow == fast.
    - Sum the square of each digit (digit * digit), not the square of the digit sum.
    """
    assert Solution().isHappy(n) is expected


def test_small_values_against_history_model():
    """Brute-force check: every n from 1 to 2000, compared against stepping with a seen-set until the
    value hits 1 or repeats.

    - Return a real bool; the test uses `is True` / `is False`, so returning 1 or None fails.
    - Starting Floyd's fast pointer at n instead of step(n) makes slow == fast at once and returns False for happy numbers.
    - Extract digits with divmod(value, 10) until value is 0; stopping at value < 10 drops the leading digit.
    """
    solver = Solution()
    for n in range(1,2001):
        current, seen = n, set()
        while current != 1 and current not in seen:
            seen.add(current)
            current = sum(int(digit)**2 for digit in str(current))
        assert solver.isHappy(n) is (current == 1), repr(n)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
