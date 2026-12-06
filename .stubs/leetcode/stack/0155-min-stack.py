# Run the tests from the repo root:
#   run 155
#   run 0155-min-stack
#   run 155 -v               # verbose output
#   run 155 -k <test_name>   # run only matching tests
#   run 155 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 155
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class MinStack:

    def __init__(self):
        raise NotImplementedError

    def push(self, val: int) -> None:
        raise NotImplementedError

    def pop(self) -> None:
        raise NotImplementedError

    def top(self) -> int | None:
        raise NotImplementedError

    def getMin(self) -> int | None:
        raise NotImplementedError


if __name__ == "__main__":
    # min_stack = MinStack()
    # min_stack.push(-2)
    # min_stack.push(0)
    # min_stack.push(-3)
    # print(min_stack.getMin())
    # # expected: -3
    # min_stack.pop()
    # print(min_stack.top())
    # # expected: 0
    # print(min_stack.getMin())
    # # expected: -2
    pass
