"""Make `from problem import ...` in each test_problem.py resolve to its sibling problem.py.

Every problem folder has its own `problem.py`, so the module name collides across
folders. While pytest imports each test module, put that module's folder first on
sys.path and drop any previously cached `problem` module.

Also raise the recursion limit (as LeetCode's judge does) so recursive solutions
pass the deep-chain tests at the problems' maximum constraints.

After a run with failures, print a "failure hints" section just above pytest's short
test summary. For each failed test it shows what the test checks, the failing case's
inputs, the assertion that failed, and likely causes. The text comes from the test file:

- The test function's docstring. Its first paragraph says what the test checks; each
  later line starting with "- " is a likely cause.
- An optional per-case note: pytest.param(..., marks=pytest.mark.hint("...")).
"""

import inspect
import sys

import pytest

sys.setrecursionlimit(100_000)

# Longest repr of one parametrized argument shown on the hint's "Input:" line
HINT_INPUT_LIMIT = 80


def pytest_configure(config):
    config.addinivalue_line("markers", "hint(text): note for one parametrized case, shown under failure hints")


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


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.when == "call" and report.failed:
        function = getattr(item, "function", None)
        case = item.get_closest_marker("hint")
        params = getattr(getattr(item, "callspec", None), "params", {})
        report.hint_doc = inspect.cleandoc(function.__doc__ or "") if function else ""
        report.hint_case = str(case.args[0]) if case and case.args else ""
        report.hint_input = ", ".join(f"{name}={_short_repr(value)}" for name, value in params.items())
        report.hint_stub = call.excinfo is not None and call.excinfo.errisinstance(NotImplementedError)
    return report


def _short_repr(value):
    text = repr(value)
    return text if len(text) <= HINT_INPUT_LIMIT else text[: HINT_INPUT_LIMIT - 3] + "..."


def pytest_terminal_summary(terminalreporter):
    tr = terminalreporter
    failed = [report for report in tr.stats.get("failed", []) if hasattr(report, "hint_doc")]
    if not failed:
        return
    tr.write_sep("=", "failure hints")
    if all(report.hint_stub for report in failed):
        tr.write_line("Solution raises NotImplementedError, so nothing is implemented yet.")
        return
    for report in failed:
        if report.hint_stub:
            continue
        summary, _, causes = report.hint_doc.partition("\n\n")
        crash = getattr(report.longrepr, "reprcrash", None)
        tr.write_line(report.nodeid.split("::", 1)[-1], bold=True, red=True)
        if summary:
            tr.write_line(f"  Checks:    {' '.join(summary.split())}")
        if report.hint_case:
            tr.write_line(f"  This case: {report.hint_case}")
        if report.hint_input:
            tr.write_line(f"  Input:     {report.hint_input}")
        if crash and crash.message:
            failure, message = _split_crash(crash.message)
            tr.write_line(f"  Failure:   {failure}")
            if message:
                tr.write_line(f"  Message:   {message}")
        bullets = _bullets(causes)
        if bullets:
            tr.write_line("  Likely causes:")
            for bullet in bullets:
                tr.write_line(f"    {bullet}")


def _split_crash(text):
    """Return (comparison, assert message) from a crash message.

    `assert got == expected, msg` crashes as "AssertionError: msg" followed by the comparison line
    ("assert 4 == 9"); show both. Without a message, the first line is the comparison or the error.
    """
    lines = text.splitlines()
    for index, line in enumerate(lines[1:], start=1):
        if line.startswith("assert "):
            message = " ".join(part.strip() for part in lines[:index])
            return line, message.removeprefix("AssertionError: ")
    return lines[0], ""


def _bullets(text):
    """Split the docstring's cause lines into bullets, joining wrapped continuation lines."""
    bullets = []
    for line in (line.strip() for line in text.splitlines()):
        if not line:
            continue
        if line.startswith("- ") or not bullets:
            bullets.append(line)
        else:
            bullets[-1] += " " + line
    return bullets
