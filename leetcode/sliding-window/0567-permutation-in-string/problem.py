# Run the tests from the repo root:
#   run 567
#   run 0567-permutation-in-string
#   run 567 -v               # verbose output
#   run 567 -k <test_name>   # run only matching tests
#   run 567 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 567
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().checkInclusion('ab', 'eidbaooo'))
    # # expected: True
    pass
