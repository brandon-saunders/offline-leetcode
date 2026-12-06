import pytest
from pytest import param
from random import Random

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("a,b,expected", [
    param("2", "3", "6", id="example-1"),
    param("123", "456", "56088", id="example-2"),
    param("0", "0", "0", id="zero-times-zero", marks=hint("Both inputs are 0; the answer is the single digit \"0\", not \"00\" or \"\".")),
    param("0", "123456789", "0", id="zero-times-long", marks=hint("Zero times anything is \"0\"; stripping leading zeros must still leave one digit.")),
    param("999", "999", "998001", id="carry-chain", marks=hint("Every column carries, so the carry pass must run across all m + n slots.")),
    param("10001", "10001", "100020001", id="inner-zeros", marks=hint("Zeros inside the result must stay; only leading zeros are stripped.")),
    param("1", "9" * 200, "9" * 200, id="one-times-200-nines", marks=hint("Multiplying by 1 returns the other number unchanged, with no extra leading zero.")),
    param("9" * 200, "9" * 200, "9" * 199 + "8" + "0" * 199 + "1", id="200-nines-squared", marks=hint("Two 200-digit inputs give a 400-digit product; this fails if you convert to int or drop a carry.")),
])
def test_cases(a, b, expected):
    """Examples and edge cases: fixed products including zeros, long carry chains, and 200-digit
    inputs. Each pair is checked in both orders, so multiply(a, b) must equal multiply(b, a).

    - Digit i of num1 times digit j of num2 belongs in slot i + j + 1 of an m + n array. Check the index.
    - After the carry pass, strip leading zeros but return \"0\" when nothing is left.
    - Process carries from the rightmost slot to the left; a forward pass leaves digits above 9.
    - The problem forbids int(num1) * int(num2); build the digits by hand.
    """
    assert Solution().multiply(a, b) == expected
    assert Solution().multiply(b, a) == expected


def test_deterministic_products():
    """Brute-force check: 200 random pairs of numbers below 10**30, compared against Python's
    exact integer product.

    - Numbers with different digit counts expose index mistakes when m != n. Check the i + j + 1 slot.
    - A random value can start with fewer digits than 30; leading-zero stripping must not remove inner zeros.
    - Reusing one Solution object across calls breaks if you keep state on self between calls.
    """
    rng = Random(43)
    solver = Solution()
    for _ in range(200):
        a, b = rng.randrange(10**30), rng.randrange(10**30)
        assert solver.multiply(str(a), str(b)) == str(a * b)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
