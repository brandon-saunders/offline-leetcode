# Run the tests from the repo root:
#   run 72
#   run 0072-edit-distance
#   run 72 -v               # verbose output
#   run 72 -k <test_name>   # run only matching tests
#   run 72 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 72
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().minDistance('horse', 'ros'))
    # # expected: 3
    pass
