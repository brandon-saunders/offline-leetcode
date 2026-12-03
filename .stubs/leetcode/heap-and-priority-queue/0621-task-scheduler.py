# Run the tests from the repo root:
#   run 621
#   run 0621-task-scheduler
#   run 621 -v               # verbose output
#   run 621 -k <test_name>   # run only matching tests
#   run 621 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 621
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:

    def leastInterval(self, tasks: list[str], n: int) -> int:
        raise NotImplementedError()


if __name__ == "__main__":
    # print(Solution().leastInterval(['A', 'A', 'A', 'B', 'B', 'B'], 2))
    # # expected: 8
    pass
