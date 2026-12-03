# Run the tests from the repo root:
#   run 2013
#   run 2013-detect-squares
#   run 2013 -v               # verbose output
#   run 2013 -k <test_name>   # run only matching tests
#   run 2013 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 2013
#   rst --all                 # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class DetectSquares:
    def __init__(self):
        raise NotImplementedError

    def add(self, point: list[int]) -> None:
        raise NotImplementedError

    def count(self, point: list[int]) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # detect_squares = DetectSquares()
    # detect_squares.add([3, 10])
    # detect_squares.add([11, 2])
    # detect_squares.add([3, 2])
    # print(detect_squares.count([11, 10]))
    # # expected: 1
    # print(detect_squares.count([14, 8]))
    # # expected: 0
    # detect_squares.add([11, 2])
    # print(detect_squares.count([11, 10]))
    # # expected: 2
    pass
