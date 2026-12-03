# Run the tests from the repo root:
#   run 416
#   run 0416-partition-equal-subset-sum
#   run 416 -v               # verbose output
#   run 416 -k <test_name>   # run only matching tests
#   run 416 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 416
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().canPartition([1, 5, 11, 5]))
    # # expected: True
    pass
