# Run the tests from the repo root:
#   run 1584
#   run 1584-min-cost-to-connect-all-points
#   run 1584 -v               # verbose output
#   run 1584 -k <test_name>   # run only matching tests
#   run 1584 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 1584
#   rst --all                 # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().minCostConnectPoints([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]))
    # # expected: 20
    pass
