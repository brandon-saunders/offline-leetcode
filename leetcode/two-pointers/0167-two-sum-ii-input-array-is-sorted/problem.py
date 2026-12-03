# Run the tests from the repo root:
#   run 167
#   run 0167-two-sum-ii-input-array-is-sorted
#   run 167 -v               # verbose output
#   run 167 -k <test_name>   # run only matching tests
#   run 167 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 167
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().twoSum([2, 7, 11, 15], 9))
    # # expected: [1, 2]
    pass
