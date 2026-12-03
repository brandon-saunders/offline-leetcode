# Run the tests from the repo root:
#   run 1
#   run 0001-two-sum
#   run 1 -v               # verbose output
#   run 1 -k <test_name>   # run only matching tests
#   run 1 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 1
#   rst --all              # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().twoSum([2, 7, 11, 15], 9))
    # # expected: [0, 1] (any order)
    pass
