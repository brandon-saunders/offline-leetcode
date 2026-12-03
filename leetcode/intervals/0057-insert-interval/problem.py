# Run the tests from the repo root:
#   run 57
#   run 0057-insert-interval
#   run 57 -v               # verbose output
#   run 57 -k <test_name>   # run only matching tests
#   run 57 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 57
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().insert([[1, 3], [6, 9]], [2, 5]))
    # # expected: [[1, 5], [6, 9]]
    pass
