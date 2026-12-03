# Run the tests from the repo root:
#   run 973
#   run 0973-k-closest-points-to-origin
#   run 973 -v               # verbose output
#   run 973 -k <test_name>   # run only matching tests
#   run 973 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 973
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:

    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        raise NotImplementedError()


if __name__ == "__main__":
    # print(Solution().kClosest([[1, 3], [-2, 2]], 1))
    # # expected: [[-2, 2]] (any order)
    pass
