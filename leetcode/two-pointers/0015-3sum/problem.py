# Run the tests from the repo root:
#   run 15
#   run 0015-3sum
#   run 15 -v               # verbose output
#   run 15 -k <test_name>   # run only matching tests
#   run 15 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 15
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().threeSum([-1, 0, 1, 2, -1, -4]))
    # # expected: [[-1, -1, 2], [-1, 0, 1]] (any order)
    pass
