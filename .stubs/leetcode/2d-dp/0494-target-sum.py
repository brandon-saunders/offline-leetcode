# Run the tests from the repo root:
#   run 494
#   run 0494-target-sum
#   run 494 -v               # verbose output
#   run 494 -k <test_name>   # run only matching tests
#   run 494 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 494
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().findTargetSumWays([1, 1, 1, 1, 1], 3))
    # # expected: 5
    pass
