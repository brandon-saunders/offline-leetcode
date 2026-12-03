# Run the tests from the repo root:
#   run 287
#   run 0287-find-the-duplicate-number
#   run 287 -v               # verbose output
#   run 287 -k <test_name>   # run only matching tests
#   run 287 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 287
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().findDuplicate([1, 3, 4, 2, 2]))
    # # expected: 2
    pass
