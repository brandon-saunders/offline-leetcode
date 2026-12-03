# Run the tests from the repo root:
#   run 778
#   run 0778-swim-in-rising-water
#   run 778 -v               # verbose output
#   run 778 -k <test_name>   # run only matching tests
#   run 778 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 778
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().swimInWater([[0, 2], [1, 3]]))
    # # expected: 3
    pass
