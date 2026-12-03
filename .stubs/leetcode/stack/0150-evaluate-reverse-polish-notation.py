# Run the tests from the repo root:
#   run 150
#   run 0150-evaluate-reverse-polish-notation
#   run 150 -v               # verbose output
#   run 150 -k <test_name>   # run only matching tests
#   run 150 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 150
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().evalRPN(['2', '1', '+', '3', '*']))
    # # expected: 9
    pass
