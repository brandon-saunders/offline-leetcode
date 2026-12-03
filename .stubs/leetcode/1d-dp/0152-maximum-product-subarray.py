# Run the tests from the repo root:
#   run 152
#   run 0152-maximum-product-subarray
#   run 152 -v               # verbose output
#   run 152 -k <test_name>   # run only matching tests
#   run 152 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 152
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().maxProduct([2, 3, -2, 4]))
    # # expected: 6
    pass
