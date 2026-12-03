# Run the tests from the repo root:
#   run 54
#   run 0054-spiral-matrix
#   run 54 -v               # verbose output
#   run 54 -k <test_name>   # run only matching tests
#   run 54 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 54
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    # # expected: [1, 2, 3, 6, 9, 8, 7, 4, 5]
    pass
