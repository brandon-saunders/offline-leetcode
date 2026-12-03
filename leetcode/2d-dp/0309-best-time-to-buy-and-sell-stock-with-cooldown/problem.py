# Run the tests from the repo root:
#   run 309
#   run 0309-best-time-to-buy-and-sell-stock-with-cooldown
#   run 309 -v               # verbose output
#   run 309 -k <test_name>   # run only matching tests
#   run 309 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 309
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().maxProfit([1, 2, 3, 0, 2]))
    # # expected: 3
    pass
