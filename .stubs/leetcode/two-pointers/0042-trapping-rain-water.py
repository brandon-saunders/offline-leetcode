# Run the tests from the repo root:
#   run 42
#   run 0042-trapping-rain-water
#   run 42 -v               # verbose output
#   run 42 -k <test_name>   # run only matching tests
#   run 42 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 42
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def trap(self, height: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
    # # expected: 6
    pass
