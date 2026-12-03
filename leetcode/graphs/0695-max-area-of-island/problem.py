# Run the tests from the repo root:
#   run 695
#   run 0695-max-area-of-island
#   run 695 -v               # verbose output
#   run 695 -k <test_name>   # run only matching tests
#   run 695 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 695
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # grid = [
    #     [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    #     [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
    #     [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    #     [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
    #     [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
    #     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    #     [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
    #     [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
    # ]
    # print(Solution().maxAreaOfIsland(grid))
    # # expected: 6
    pass
