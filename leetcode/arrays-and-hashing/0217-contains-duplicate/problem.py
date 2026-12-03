# Run the tests from the repo root:
#   run 217
#   run 0217-contains-duplicate
#   run 217 -v               # verbose output
#   run 217 -k <test_name>   # run only matching tests
#   run 217 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 217
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().containsDuplicate([1, 2, 3, 1]))
    # # expected: True
    pass
