# Run the tests from the repo root:
#   run 20
#   run 0020-valid-parentheses
#   run 20 -v               # verbose output
#   run 20 -k <test_name>   # run only matching tests
#   run 20 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 20
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def isValid(self, s: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().isValid('()'))
    # # expected: True
    pass
