import pytest
from random import Random

from problem import Solution


@pytest.mark.parametrize("a,b,expected", [
    ("2", "3", "6"), ("123", "456", "56088"), ("0", "0", "0"),
    ("0", "123456789", "0"), ("999", "999", "998001"),
    ("10001", "10001", "100020001"), ("1", "9" * 200, "9" * 200),
    ("9" * 200, "9" * 200, "9" * 199 + "8" + "0" * 199 + "1"),
])
def test_cases(a, b, expected):
    assert Solution().multiply(a, b) == expected
    assert Solution().multiply(b, a) == expected


def test_deterministic_products():
    rng = Random(43)
    solver = Solution()
    for _ in range(200):
        a, b = rng.randrange(10**30), rng.randrange(10**30)
        assert solver.multiply(str(a), str(b)) == str(a * b)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
