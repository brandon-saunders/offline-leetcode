# Run the tests from the repo root:
#   run 215
#   run 0215-kth-largest-element-in-an-array
#   run 215 -v               # verbose output
#   run 215 -k <test_name>   # run only matching tests
#   run 215 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 215
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:

    def findKthLargest(self, nums: list[int], k: int) -> int:
        raise NotImplementedError()


if __name__ == "__main__":
    # print(Solution().findKthLargest([3, 2, 1, 5, 6, 4], 2))
    # # expected: 5
    pass
