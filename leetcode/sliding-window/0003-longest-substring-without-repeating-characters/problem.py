# Run the tests from the repo root:
#   run 3
#   run 0003-longest-substring-without-repeating-characters
#   run 3 -v               # verbose output
#   run 3 -k <test_name>   # run only matching tests
#   run 3 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 3
#   rst --all              # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().lengthOfLongestSubstring('abcabcbb'))
    # # expected: 3
    pass
