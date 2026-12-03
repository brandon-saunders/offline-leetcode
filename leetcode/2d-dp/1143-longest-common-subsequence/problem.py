# Run the tests from the repo root:
#   run 1143
#   run 1143-longest-common-subsequence
#   run 1143 -v               # verbose output
#   run 1143 -k <test_name>   # run only matching tests
#   run 1143 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 1143
#   rst --all                 # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().longestCommonSubsequence('abcde', 'ace'))
    # # expected: 3
    pass
