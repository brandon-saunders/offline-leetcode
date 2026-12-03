import pytest

from problem import Solution


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (2, [0, 1, 1]),
        (5, [0, 1, 1, 2, 1, 2]),
        (0, [0]),
        (1, [0, 1]),
    ],
)
def test_examples_and_zero(n, expected):
    assert Solution().countBits(n) == expected


@pytest.mark.parametrize("n", [3, 7, 8, 15, 16, 31, 32, 63, 64, 255, 256, 100000])
def test_complete_counts(n):
    result = Solution().countBits(n)
    assert isinstance(result, list)
    assert len(result) == n + 1
    assert result == [value.bit_count() for value in range(n + 1)]


def test_repeated_calls():
    solution = Solution()
    assert solution.countBits(2) == [0, 1, 1]
    assert solution.countBits(0) == [0]
    assert solution.countBits(2) == [0, 1, 1]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
