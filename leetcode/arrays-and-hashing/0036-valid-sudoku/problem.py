# Run the tests from the repo root:
#   run 36
#   run 0036-valid-sudoku
#   run 36 -v               # verbose output
#   run 36 -k <test_name>   # run only matching tests
#   run 36 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 36
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # board = [
    #     ['5', '3', '.', '.', '7', '.', '.', '.', '.'],
    #     ['6', '.', '.', '1', '9', '5', '.', '.', '.'],
    #     ['.', '9', '8', '.', '.', '.', '.', '6', '.'],
    #     ['8', '.', '.', '.', '6', '.', '.', '.', '3'],
    #     ['4', '.', '.', '8', '.', '3', '.', '.', '1'],
    #     ['7', '.', '.', '.', '2', '.', '.', '.', '6'],
    #     ['.', '6', '.', '.', '.', '.', '2', '8', '.'],
    #     ['.', '.', '.', '4', '1', '9', '.', '.', '5'],
    #     ['.', '.', '.', '.', '8', '.', '.', '7', '9'],
    # ]
    # print(Solution().isValidSudoku(board))
    # # expected: True
    pass
