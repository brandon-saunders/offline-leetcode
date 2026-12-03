# Run the tests from the repo root:
#   run 43
#   run 0043-multiply-strings
#   run 43 -v               # verbose output
#   run 43 -k <test_name>   # run only matching tests
#   run 43 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 43
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().multiply('2', '3'))
    # # expected: '6'
    pass
