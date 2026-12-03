# Run the tests from the repo root:
#   run 127
#   run 0127-word-ladder
#   run 127 -v               # verbose output
#   run 127 -k <test_name>   # run only matching tests
#   run 127 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 127
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().ladderLength('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']))
    # # expected: 5
    pass
