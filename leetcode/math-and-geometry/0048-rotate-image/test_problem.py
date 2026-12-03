import pytest

from problem import Solution


@pytest.mark.parametrize("original,expected", [
    ([[1,2,3],[4,5,6],[7,8,9]], [[7,4,1],[8,5,2],[9,6,3]]),
    ([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]],
     [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]),
    ([[0]], [[0]]), ([[-1000,1000],[7,-9]], [[7,-1000],[-9,1000]]),
])
def test_examples_and_boundaries(original, expected):
    matrix = [row[:] for row in original]
    alias = matrix
    assert Solution().rotate(matrix) is None
    assert alias == expected


@pytest.mark.parametrize("n", range(1, 21))
def test_coordinate_mapping_and_four_turns(n):
    original = [[r*n+c-200 for c in range(n)] for r in range(n)]
    matrix = [row[:] for row in original]
    solver = Solution()
    assert solver.rotate(matrix) is None
    for r in range(n):
        for c in range(n):
            assert matrix[c][n-1-r] == original[r][c]
    for _ in range(3):
        assert solver.rotate(matrix) is None
    assert matrix == original


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
