# Run the tests from the repo root:
#   run 417
#   run 0417-pacific-atlantic-water-flow
#   run 417 -v               # verbose output
#   run 417 -k <test_name>   # run only matching tests
#   run 417 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 417
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    # print(Solution().pacificAtlantic(heights))
    # # expected: [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]] (any order)
    pass
