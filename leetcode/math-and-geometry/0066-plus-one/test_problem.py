import pytest

from problem import Solution


@pytest.mark.parametrize("digits,expected", [
    ([1,2,3],[1,2,4]), ([4,3,2,1],[4,3,2,2]), ([9],[1,0]),
    ([0],[1]), ([1,2,9,9],[1,3,0,0]), ([9,0,0],[9,0,1]),
    ([9]*100,[1]+[0]*100), ([1]+[0]*99,[1]+[0]*98+[1]),
])
def test_examples_and_carries(digits, expected):
    assert Solution().plusOne(digits[:]) == expected


def test_small_values():
    solver = Solution()
    for number in range(2000):
        digits = list(map(int,str(number)))
        assert solver.plusOne(digits) == list(map(int,str(number+1)))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
