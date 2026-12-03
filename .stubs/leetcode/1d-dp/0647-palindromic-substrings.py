# Run the tests from the repo root:
#   run 647
#   run 0647-palindromic-substrings
#   run 647 -v               # verbose output
#   run 647 -k <test_name>   # run only matching tests
#   run 647 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 647
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def countSubstrings(self, s: str) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().countSubstrings('abc'))
    # # expected: 3
    pass
