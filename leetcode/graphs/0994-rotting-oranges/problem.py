# Run the tests from the repo root:
#   run 994
#   run 0994-rotting-oranges
#   run 994 -v               # verbose output
#   run 994 -k <test_name>   # run only matching tests
#   run 994 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 994
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().orangesRotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]))
    # # expected: 4
    pass
