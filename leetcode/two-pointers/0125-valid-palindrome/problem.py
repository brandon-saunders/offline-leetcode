# Run the tests from the repo root:
#   run 125
#   run 0125-valid-palindrome
#   run 125 -v               # verbose output
#   run 125 -k <test_name>   # run only matching tests
#   run 125 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 125
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def isPalindrome(self, s: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().isPalindrome('A man, a plan, a canal: Panama'))
    # # expected: True
    pass
