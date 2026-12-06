"""Make `from problem import ...` in each test_problem.py resolve to its sibling problem.py.

Every problem folder has its own `problem.py`, so the module name collides across
folders. While pytest imports each test module, put that module's folder first on
sys.path and drop any previously cached `problem` module.

Also raise the recursion limit (as LeetCode's judge does) so recursive solutions
pass the deep-chain tests at the problems' maximum constraints.

When a test fails, print a "test info" section with the INPUT, EXPECTED and OUTPUT of
the failing solution call, recorded by testinfo.check() or testinfo.run_ops(). It comes
before pytest's FAILURES section, so the traceback appears underneath it.
"""

import sys
from pathlib import Path

import pytest

REPO_ROOT = str(Path(__file__).resolve().parent)
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

import testinfo  # noqa: E402  (needs REPO_ROOT on sys.path)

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


def pytest_runtest_setup(item):
    testinfo.reset()


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.when == "call" and report.failed:
        report.testinfo_lines = testinfo.render(testinfo.current())
    return report


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_terminal_summary(terminalreporter):
    # tryfirst makes this wrapper run before the terminal reporter's own, which prints FAILURES
    tr = terminalreporter
    for report in tr.stats.get("failed", []):
        lines = getattr(report, "testinfo_lines", None)
        if lines is None:
            continue
        tr.write_sep("=", "test info")
        tr.write_line(report.nodeid.split("::", 1)[-1], bold=True, red=True)
        tr.write_line("")
        for line in lines:
            tr.write_line(line)
        tr.write_line("")
    return (yield)
