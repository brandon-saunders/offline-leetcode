# Run the tests from the repo root:
#   run 703
#   run 0703-kth-largest-element-in-a-stream
#   run 703 -v               # verbose output
#   run 703 -k <test_name>   # run only matching tests
#   run 703 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 703
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        raise NotImplementedError()

    def add(self, val: int) -> int:
        raise NotImplementedError()


if __name__ == "__main__":
    # kth_largest = KthLargest(3, [4, 5, 8, 2])
    # print(kth_largest.add(3))
    # # expected: 4
    # print(kth_largest.add(5))
    # # expected: 5
    # print(kth_largest.add(10))
    # # expected: 5
    # print(kth_largest.add(9))
    # # expected: 8
    # print(kth_largest.add(4))
    # # expected: 8
    pass
