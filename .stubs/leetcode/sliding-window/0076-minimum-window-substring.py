# Run the tests from the repo root:
#   run 76
#   run 0076-minimum-window-substring
#   run 76 -v               # verbose output
#   run 76 -k <test_name>   # run only matching tests
#   run 76 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 76
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().minWindow('ADOBECODEBANC', 'ABC'))
    # # expected: 'BANC'
    pass
