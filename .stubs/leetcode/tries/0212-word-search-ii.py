# Run the tests from the repo root:
#   run 212
#   run 0212-word-search-ii
#   run 212 -v               # verbose output
#   run 212 -k <test_name>   # run only matching tests
#   run 212 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 212
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        raise NotImplementedError


if __name__ == "__main__":
    # board = [['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']]
    # words = ['oath', 'pea', 'eat', 'rain']
    # print(Solution().findWords(board, words))
    # # expected: ['eat', 'oath'] (any order)
    pass
