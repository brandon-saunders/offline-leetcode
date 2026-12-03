# Run the tests from the repo root:
#   run 743
#   run 0743-network-delay-time
#   run 743 -v               # verbose output
#   run 743 -k <test_name>   # run only matching tests
#   run 743 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 743
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().networkDelayTime([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2))
    # # expected: 2
    pass
