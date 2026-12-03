# Run the tests from the repo root:
#   run 4
#   run 0004-median-of-two-sorted-arrays
#   run 4 -v               # verbose output
#   run 4 -k <test_name>   # run only matching tests
#   run 4 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 4
#   rst --all              # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().findMedianSortedArrays([1, 3], [2]))
    # # expected: 2.0
    pass
