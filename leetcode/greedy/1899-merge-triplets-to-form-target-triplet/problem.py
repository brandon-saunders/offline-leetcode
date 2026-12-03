# Run the tests from the repo root:
#   run 1899
#   run 1899-merge-triplets-to-form-target-triplet
#   run 1899 -v               # verbose output
#   run 1899 -k <test_name>   # run only matching tests
#   run 1899 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 1899
#   rst --all                 # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().mergeTriplets([[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]))
    # # expected: True
    pass
