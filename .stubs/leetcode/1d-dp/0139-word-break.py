# Run the tests from the repo root:
#   run 139
#   run 0139-word-break
#   run 139 -v               # verbose output
#   run 139 -k <test_name>   # run only matching tests
#   run 139 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 139
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().wordBreak('leetcode', ['leet', 'code']))
    # # expected: True
    pass
