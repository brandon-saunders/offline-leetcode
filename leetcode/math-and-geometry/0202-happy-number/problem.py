# Run the tests from the repo root:
#   run 202
#   run 0202-happy-number
#   run 202 -v               # verbose output
#   run 202 -k <test_name>   # run only matching tests
#   run 202 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 202
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def isHappy(self, n: int) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().isHappy(19))
    # # expected: True
    pass
