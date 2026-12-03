# Run the tests from the repo root:
#   run 347
#   run 0347-top-k-frequent-elements
#   run 347 -v               # verbose output
#   run 347 -k <test_name>   # run only matching tests
#   run 347 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 347
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().topKFrequent([1, 1, 1, 2, 2, 3], 2))
    # # expected: [1, 2]
    pass
