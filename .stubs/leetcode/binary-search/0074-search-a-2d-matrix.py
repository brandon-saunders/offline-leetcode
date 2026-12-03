# Run the tests from the repo root:
#   run 74
#   run 0074-search-a-2d-matrix
#   run 74 -v               # verbose output
#   run 74 -k <test_name>   # run only matching tests
#   run 74 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 74
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3))
    # # expected: True
    pass
