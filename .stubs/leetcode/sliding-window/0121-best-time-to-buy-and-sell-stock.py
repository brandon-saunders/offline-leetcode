# Run the tests from the repo root:
#   run 121
#   run 0121-best-time-to-buy-and-sell-stock
#   run 121 -v               # verbose output
#   run 121 -k <test_name>   # run only matching tests
#   run 121 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 121
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().maxProfit([7, 1, 5, 3, 6, 4]))
    # # expected: 5
    pass
