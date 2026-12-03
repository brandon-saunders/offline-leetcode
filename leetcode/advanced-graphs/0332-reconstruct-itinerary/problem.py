# Run the tests from the repo root:
#   run 332
#   run 0332-reconstruct-itinerary
#   run 332 -v               # verbose output
#   run 332 -k <test_name>   # run only matching tests
#   run 332 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 332
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        raise NotImplementedError


if __name__ == "__main__":
    # print(Solution().findItinerary([['MUC', 'LHR'], ['JFK', 'MUC'], ['SFO', 'SJC'], ['LHR', 'SFO']]))
    # # expected: ['JFK', 'MUC', 'LHR', 'SFO', 'SJC']
    pass
