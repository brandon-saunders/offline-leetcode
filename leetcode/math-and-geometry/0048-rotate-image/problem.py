# Run the tests from the repo root:
#   run 48
#   run 0048-rotate-image
#   run 48 -v               # verbose output
#   run 48 -k <test_name>   # run only matching tests
#   run 48 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 48
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        raise NotImplementedError


if __name__ == "__main__":
    # matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    # Solution().rotate(matrix)
    # print(matrix)
    # # expected: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    pass
