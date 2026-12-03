# Run the tests from the repo root:
#   run 97
#   run 0097-interleaving-string
#   run 97 -v               # verbose output
#   run 97 -k <test_name>   # run only matching tests
#   run 97 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 97
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().isInterleave('aabcc', 'dbbca', 'aadbbcbcac'))
    # # expected: True
    pass
