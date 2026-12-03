# Run the tests from the repo root:
#   run 136
#   run 0136-single-number
#   run 136 -v               # verbose output
#   run 136 -k <test_name>   # run only matching tests
#   run 136 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 136
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().singleNumber([2, 2, 1]))
    # # expected: 1
    pass
