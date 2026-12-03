# Run the tests from the repo root:
#   run 84
#   run 0084-largest-rectangle-in-histogram
#   run 84 -v               # verbose output
#   run 84 -k <test_name>   # run only matching tests
#   run 84 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 84
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().largestRectangleArea([2, 1, 5, 6, 2, 3]))
    # # expected: 10
    pass
