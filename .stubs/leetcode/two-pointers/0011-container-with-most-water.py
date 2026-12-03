# Run the tests from the repo root:
#   run 11
#   run 0011-container-with-most-water
#   run 11 -v               # verbose output
#   run 11 -k <test_name>   # run only matching tests
#   run 11 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 11
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def maxArea(self, height: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))
    # # expected: 49
    pass
