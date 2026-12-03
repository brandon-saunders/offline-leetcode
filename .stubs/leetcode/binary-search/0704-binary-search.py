# Run the tests from the repo root:
#   run 704
#   run 0704-binary-search
#   run 704 -v               # verbose output
#   run 704 -k <test_name>   # run only matching tests
#   run 704 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 704
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().search([-1, 0, 3, 5, 9, 12], 9))
    # # expected: 4
    pass
