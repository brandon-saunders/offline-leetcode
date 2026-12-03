# Run the tests from the repo root:
#   run 684
#   run 0684-redundant-connection
#   run 684 -v               # verbose output
#   run 684 -k <test_name>   # run only matching tests
#   run 684 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 684
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().findRedundantConnection([[1, 2], [1, 3], [2, 3]]))
    # # expected: [2, 3]
    pass
