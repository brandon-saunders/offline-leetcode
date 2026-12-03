# Run the tests from the repo root:
#   run 295
#   run 0295-find-median-from-data-stream
#   run 295 -v               # verbose output
#   run 295 -k <test_name>   # run only matching tests
#   run 295 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 295
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class MedianFinder:

    def __init__(self):
        raise NotImplementedError()

    def addNum(self, num: int) -> None:
        raise NotImplementedError()

    def findMedian(self) -> float:
        raise NotImplementedError()


if __name__ == "__main__":
    # median_finder = MedianFinder()
    # median_finder.addNum(1)
    # median_finder.addNum(2)
    # print(median_finder.findMedian())
    # # expected: 1.5
    # median_finder.addNum(3)
    # print(median_finder.findMedian())
    # # expected: 2.0
    pass
