import pytest
from pytest import param
from random import Random

from problem import Solution
from testinfo import check


@pytest.mark.parametrize("a,b,expected", [
    param("2", "3", "6", id="example-1"),
    param("123", "456", "56088", id="example-2"),
    param("0", "0", "0", id="zero-times-zero"),
    param("0", "123456789", "0", id="zero-times-long"),
    param("999", "999", "998001", id="carry-chain"),
    param("10001", "10001", "100020001", id="inner-zeros"),
    param("1", "9" * 200, "9" * 200, id="one-times-200-nines"),
    param("9" * 200, "9" * 200, "9" * 199 + "8" + "0" * 199 + "1", id="200-nines-squared"),
])
def test_cases(a, b, expected):
    """Examples and edge cases: fixed products including zeros, long carry chains, and 200-digit
    inputs. Each pair is checked in both orders, so multiply(a, b) must equal multiply(b, a)."""
    check(lambda: Solution().multiply(a, b), expected, inputs={"num1": a, "num2": b})
    check(lambda: Solution().multiply(b, a), expected, inputs={"num1": b, "num2": a})


def test_deterministic_products():
    """Brute-force check: 200 random pairs of numbers below 10**30, compared against Python's
    exact integer product."""
    rng = Random(43)
    solver = Solution()
    for _ in range(200):
        a, b = rng.randrange(10**30), rng.randrange(10**30)
        check(lambda: solver.multiply(str(a), str(b)), str(a * b), inputs={"num1": str(a), "num2": str(b)})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
