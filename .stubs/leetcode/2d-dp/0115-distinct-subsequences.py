# Run the tests from the repo root:
#   run 115
#   run 0115-distinct-subsequences
#   run 115 -v               # verbose output
#   run 115 -k <test_name>   # run only matching tests
#   run 115 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 115
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().numDistinct('rabbbit', 'rabbit'))
    # # expected: 3
    pass
