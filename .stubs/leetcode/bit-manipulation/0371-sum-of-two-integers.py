# Run the tests from the repo root:
#   run 371
#   run 0371-sum-of-two-integers
#   run 371 -v               # verbose output
#   run 371 -k <test_name>   # run only matching tests
#   run 371 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 371
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def getSum(self, a: int, b: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().getSum(1, 2))
    # # expected: 3
    pass
