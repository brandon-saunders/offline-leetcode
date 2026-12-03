# Run the tests from the repo root:
#   run 53
#   run 0053-maximum-subarray
#   run 53 -v               # verbose output
#   run 53 -k <test_name>   # run only matching tests
#   run 53 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 53
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    # # expected: 6
    pass
