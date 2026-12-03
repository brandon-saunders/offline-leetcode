# Run the tests from the repo root:
#   run 73
#   run 0073-set-matrix-zeroes
#   run 73 -v               # verbose output
#   run 73 -k <test_name>   # run only matching tests
#   run 73 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 73
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        raise NotImplementedError


if __name__ == "__main__":
    # matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    # Solution().setZeroes(matrix)
    # print(matrix)
    # # expected: [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    pass
