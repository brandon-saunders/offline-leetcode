# Run the tests from the repo root:
#   run 22
#   run 0022-generate-parentheses
#   run 22 -v               # verbose output
#   run 22 -k <test_name>   # run only matching tests
#   run 22 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 22
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().generateParenthesis(3))
    # # expected: ['((()))', '(()())', '(())()', '()(())', '()()()'] (any order)
    pass
