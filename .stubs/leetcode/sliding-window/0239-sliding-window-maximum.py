# Run the tests from the repo root:
#   run 239
#   run 0239-sliding-window-maximum
#   run 239 -v               # verbose output
#   run 239 -k <test_name>   # run only matching tests
#   run 239 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 239
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3))
    # # expected: [3, 3, 5, 5, 6, 7]
    pass
