# Run the tests from the repo root:
#   run 79
#   run 0079-word-search
#   run 79 -v               # verbose output
#   run 79 -k <test_name>   # run only matching tests
#   run 79 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 79
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # board = [['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']]
    # print(Solution().exist(board, 'ABCCED'))
    # # expected: True
    pass
