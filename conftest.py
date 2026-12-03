"""Make `from problem import ...` in each test_problem.py resolve to its sibling problem.py.

Every problem folder has its own `problem.py`, so the module name collides across
folders. While pytest imports each test module, put that module's folder first on
sys.path and drop any previously cached `problem` module.

Also raise the recursion limit (as LeetCode's judge does) so recursive solutions
pass the deep-chain tests at the problems' maximum constraints.
"""

import sys

import pytest

sys.setrecursionlimit(100_000)


@pytest.hookimpl(wrapper=True)
def pytest_make_collect_report(collector):
    if not (isinstance(collector, pytest.Module) and collector.path.name == "test_problem.py"):
        return (yield)

    problem_dir = str(collector.path.parent)
    sys.modules.pop("problem", None)
    sys.path.insert(0, problem_dir)
    try:
        return (yield)
    finally:
        sys.path.remove(problem_dir)
        sys.modules.pop("problem", None)
