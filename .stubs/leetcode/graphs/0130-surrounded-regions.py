# Run the tests from the repo root:
#   run 130
#   run 0130-surrounded-regions
#   run 130 -v               # verbose output
#   run 130 -k <test_name>   # run only matching tests
#   run 130 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 130
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        raise NotImplementedError


if __name__ == "__main__":
    # board = [['X', 'X', 'X', 'X'], ['X', 'O', 'O', 'X'], ['X', 'X', 'O', 'X'], ['X', 'O', 'X', 'X']]
    # Solution().solve(board)
    # print(board)
    # # expected: [['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'O', 'X', 'X']]
    pass
