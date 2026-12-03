import math
import pytest

from problem import Solution


@pytest.mark.parametrize("x,n,expected", [
    (2.0,10,1024.0), (2.1,3,9.261), (2.0,-2,0.25),
    (0.0,1,0.0), (0.0,2147483647,0.0), (3.5,0,1.0),
    (-2.0,3,-8.0), (-2.0,4,16.0), (-2.0,-3,-0.125),
    (-1.0,-2147483648,1.0), (-1.0,2147483647,-1.0),
    (1.0,-2147483648,1.0), (2.0,-2147483648,0.0),
    (0.5,1000,0.5**1000), (1.000000001,2147483647,1.000000001**2147483647),
])
def test_powers(x, n, expected):
    actual = Solution().myPow(x, n)
    assert math.isclose(actual, expected, rel_tol=1e-7, abs_tol=0.0)


def test_small_signed_exponents():
    solver = Solution()
    for x in (-1.25, -0.75, 0.5, 1.0, 1.125):
        for n in range(-20, 21):
            assert math.isclose(solver.myPow(x, n), x**n, rel_tol=1e-10, abs_tol=0.0)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
