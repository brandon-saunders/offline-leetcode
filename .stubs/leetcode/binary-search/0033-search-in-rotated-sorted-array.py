# Run the tests from the repo root:
#   run 33
#   run 0033-search-in-rotated-sorted-array
#   run 33 -v               # verbose output
#   run 33 -k <test_name>   # run only matching tests
#   run 33 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 33
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().search([4, 5, 6, 7, 0, 1, 2], 0))
    # # expected: 4
    pass
