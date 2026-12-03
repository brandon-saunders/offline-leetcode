# Run the tests from the repo root:
#   run 678
#   run 0678-valid-parenthesis-string
#   run 678 -v               # verbose output
#   run 678 -k <test_name>   # run only matching tests
#   run 678 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 678
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def checkValidString(self, s: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().checkValidString('()'))
    # # expected: True
    pass
