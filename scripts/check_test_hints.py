#!/usr/bin/env python3
"""Check that test_problem.py files carry the text the "failure hints" section prints.

Usage:
    python3 scripts/check_test_hints.py                 # every test_problem.py in the repo
    python3 scripts/check_test_hints.py PATH [PATH...]  # specific test files or problem folders

Rules (see conftest.py for how the hints are printed):
- Every test function has a docstring. Its first paragraph starts with a type label and a colon,
  such as "Examples:", "Edge case:", "Brute-force check:", "Performance:" or "Basic:".
- After a blank line, the docstring lists at least one likely cause on a line starting with "- ".
- A literal parametrize table of tuples, lists, or dicts gives each case a readable id, through
  pytest.param(..., id="...") or the ids= argument.

Exits with status 1 and lists the problems if any file breaks a rule.
"""

from __future__ import annotations

import ast
import inspect
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEST_ROOTS = ("leetcode", "oa-prep", "project-based")
TEST_FILE_NAME = "test_problem.py"
LABEL_STARTS = ("Basic", "Example", "Edge case", "Brute-force check", "Performance")
LABEL_MAX_LENGTH = 40


def test_functions(tree: ast.Module) -> list[ast.FunctionDef]:
    functions = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test"):
            functions.append(node)
        elif isinstance(node, ast.ClassDef) and node.name.startswith("Test"):
            functions.extend(
                child for child in node.body if isinstance(child, ast.FunctionDef) and child.name.startswith("test")
            )
    return functions


def docstring_problems(function: ast.FunctionDef) -> list[str]:
    doc = ast.get_docstring(function)
    if not doc:
        return ["missing docstring"]
    summary, _, causes = inspect.cleandoc(doc).partition("\n\n")
    problems = []
    label, colon, _ = summary.partition(":")
    if not colon or len(label) > LABEL_MAX_LENGTH or not label.startswith(LABEL_STARTS):
        problems.append(f"docstring should start with a type label such as {', '.join(l + ':' for l in LABEL_STARTS)}")
    if not any(line.strip().startswith("- ") for line in causes.splitlines()):
        problems.append('docstring needs at least one "- " likely-cause line after a blank line')
    return problems


def is_param_call(node: ast.expr) -> bool:
    if not isinstance(node, ast.Call):
        return False
    func = node.func
    name = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", "")
    return name == "param"


def parametrize_problems(function: ast.FunctionDef) -> list[str]:
    problems = []
    for decorator in function.decorator_list:
        if not (isinstance(decorator, ast.Call) and isinstance(decorator.func, ast.Attribute)):
            continue
        if decorator.func.attr != "parametrize" or len(decorator.args) < 2:
            continue
        if any(keyword.arg == "ids" for keyword in decorator.keywords):
            continue
        table = decorator.args[1]
        if not isinstance(table, (ast.List, ast.Tuple)):
            continue
        unnamed = [
            element
            for element in table.elts
            if isinstance(element, (ast.Tuple, ast.List, ast.Dict, ast.Set)) and not is_param_call(element)
        ]
        if unnamed:
            problems.append(
                f"parametrize table has {len(unnamed)} case(s) without a readable id "
                '(use pytest.param(..., id="...") or ids=)'
            )
    return problems


def check_file(path: Path) -> list[str]:
    try:
        tree = ast.parse(path.read_text(), filename=str(path))
    except SyntaxError as exc:
        return [f"syntax error: {exc}"]
    functions = test_functions(tree)
    if not functions:
        return ["no test functions found"]
    problems = []
    for function in functions:
        for problem in docstring_problems(function) + parametrize_problems(function):
            problems.append(f"{function.name} (line {function.lineno}): {problem}")
    return problems


def collect(args: list[str]) -> list[Path]:
    if not args:
        return sorted(p for root in TEST_ROOTS for p in (REPO_ROOT / root).glob(f"**/{TEST_FILE_NAME}"))
    paths = []
    for arg in args:
        path = Path(arg).resolve()
        paths.append(path / TEST_FILE_NAME if path.is_dir() else path)
    return paths


def main(argv: list[str]) -> int:
    if argv and argv[0] in {"-h", "--help"}:
        print(__doc__.strip())
        return 0
    paths = collect(argv)
    bad = 0
    for path in paths:
        problems = check_file(path) if path.is_file() else [f"not found: {path}"]
        if problems:
            bad += 1
            shown = path.relative_to(REPO_ROOT) if REPO_ROOT in path.parents else path
            print(shown)
            for problem in problems:
                print(f"  {problem}")
    print(f"{len(paths) - bad}/{len(paths)} test files pass the hint checks")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
