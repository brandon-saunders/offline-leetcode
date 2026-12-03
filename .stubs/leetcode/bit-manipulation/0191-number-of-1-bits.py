# Run the tests from the repo root:
#   run 191
#   run 0191-number-of-1-bits
#   run 191 -v               # verbose output
#   run 191 -k <test_name>   # run only matching tests
#   run 191 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 191
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def hammingWeight(self, n: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().hammingWeight(11))
    # # expected: 3
    pass
