# Run the tests from the repo root:
#   run 1046
#   run 1046-last-stone-weight
#   run 1046 -v               # verbose output
#   run 1046 -k <test_name>   # run only matching tests
#   run 1046 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 1046
#   rst --all                 # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:

    def lastStoneWeight(self, stones: list[int]) -> int:
        raise NotImplementedError()


if __name__ == "__main__":
    # print(Solution().lastStoneWeight([2, 7, 4, 1, 8, 1]))
    # # expected: 1
    pass
