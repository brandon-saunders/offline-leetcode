# Run the tests from the repo root:
#   run 5
#   run 0005-longest-palindromic-substring
#   run 5 -v               # verbose output
#   run 5 -k <test_name>   # run only matching tests
#   run 5 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 5
#   rst --all              # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def longestPalindrome(self, s: str) -> str:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().longestPalindrome('babad'))
    # # expected: 'bab' (or 'aba')
    pass
