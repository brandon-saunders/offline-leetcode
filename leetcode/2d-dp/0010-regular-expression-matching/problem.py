# Run the tests from the repo root:
#   run 10
#   run 0010-regular-expression-matching
#   run 10 -v               # verbose output
#   run 10 -k <test_name>   # run only matching tests
#   run 10 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 10
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().isMatch('aa', 'a'))
    # # expected: False
    pass
