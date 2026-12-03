import pytest

from problem import Solution


@pytest.mark.parametrize("n,expected", [
    (19,True),(2,False),(1,True),(7,True),(10,True),(1000000000,True),
    (4,False),(16,False),(37,False),(58,False),(89,False),(145,False),
    (42,False),(20,False),(2147483647,False),(1111111,True),
])
def test_examples_and_cycles(n, expected):
    assert Solution().isHappy(n) is expected


def test_small_values_against_history_model():
    solver = Solution()
    for n in range(1,2001):
        current, seen = n, set()
        while current != 1 and current not in seen:
            seen.add(current)
            current = sum(int(digit)**2 for digit in str(current))
        assert solver.isHappy(n) is (current == 1)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
