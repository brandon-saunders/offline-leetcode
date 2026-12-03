# Run the tests from the repo root:
#   run 200
#   run 0200-number-of-islands
#   run 200 -v               # verbose output
#   run 200 -k <test_name>   # run only matching tests
#   run 200 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 200
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # grid = [
    #     ['1', '1', '1', '1', '0'],
    #     ['1', '1', '0', '1', '0'],
    #     ['1', '1', '0', '0', '0'],
    #     ['0', '0', '0', '0', '0'],
    # ]
    # print(Solution().numIslands(grid))
    # # expected: 1
    pass
