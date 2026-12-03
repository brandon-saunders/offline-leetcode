# Run the tests from the repo root:
#   run 787
#   run 0787-cheapest-flights-within-k-stops
#   run 787 -v               # verbose output
#   run 787 -k <test_name>   # run only matching tests
#   run 787 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 787
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # n = 4
    # flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    # src = 0
    # dst = 3
    # k = 1
    # print(Solution().findCheapestPrice(n, flights, src, dst, k))
    # # expected: 700
    pass
