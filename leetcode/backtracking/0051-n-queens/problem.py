# Run the tests from the repo root:
#   run 51
#   run 0051-n-queens
#   run 51 -v               # verbose output
#   run 51 -k <test_name>   # run only matching tests
#   run 51 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 51
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().solveNQueens(4))
    # # expected: [['.Q..', '...Q', 'Q...', '..Q.'], ['..Q.', 'Q...', '...Q', '.Q..']] (any order)
    pass
