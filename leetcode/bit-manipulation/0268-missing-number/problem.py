# Run the tests from the repo root:
#   run 268
#   run 0268-missing-number
#   run 268 -v               # verbose output
#   run 268 -k <test_name>   # run only matching tests
#   run 268 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 268
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().missingNumber([3, 0, 1]))
    # # expected: 2
    pass
