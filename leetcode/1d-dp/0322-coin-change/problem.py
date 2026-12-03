# Run the tests from the repo root:
#   run 322
#   run 0322-coin-change
#   run 322 -v               # verbose output
#   run 322 -k <test_name>   # run only matching tests
#   run 322 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 322
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().coinChange([1, 2, 5], 11))
    # # expected: 3
    pass
