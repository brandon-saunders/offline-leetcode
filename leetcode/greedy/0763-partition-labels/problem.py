# Run the tests from the repo root:
#   run 763
#   run 0763-partition-labels
#   run 763 -v               # verbose output
#   run 763 -k <test_name>   # run only matching tests
#   run 763 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 763
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().partitionLabels('ababcbacadefegdehijhklij'))
    # # expected: [9, 7, 8]
    pass
