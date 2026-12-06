#!/usr/bin/env python3
"""Check that test_problem.py files report INPUT, EXPECTED and OUTPUT for the "test info" section.

Usage:
    python3 scripts/check_tests.py                    # every test_problem.py in the repo
    python3 scripts/check_tests.py PATH [PATH...]     # specific test files or problem folders
    python3 scripts/check_tests.py --stubs [PATH...]  # also run the tests against the blank stubs

Static rules (see testinfo.py for the helpers):
- The file imports check and/or run_ops from testinfo and calls at least one of them.
- No leftover failure hints: no pytest.mark.hint marks and no "- " likely-cause lines in test docstrings.
- A literal parametrize table of tuples, lists, or dicts gives each case a readable id, through
  pytest.param(..., id="...") or the ids= argument.

--stubs copies each problem folder into a temp directory with its blank stub from .stubs/ as
problem.py, runs pytest, and checks that every test fails with the failing call recorded (so the
test info shows INPUT, EXPECTED and OUTPUT instead of "No solution call failed ...").

Exits with status 1 and lists the problems if any file breaks a rule.
"""

from __future__ import annotations

import ast
import inspect
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEST_ROOTS = ("leetcode", "oa-prep", "project-based")
TEST_FILE_NAME = "test_problem.py"
HELPERS = {"check", "run_ops"}
UNRECORDED = "No solution call failed through check() or run_ops()"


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


def hint_problems(function: ast.FunctionDef) -> list[str]:
    doc = ast.get_docstring(function) or ""
    if any(line.strip().startswith("- ") for line in inspect.cleandoc(doc).splitlines()):
        return ['docstring still has "- " likely-cause lines (failure hints were removed)']
    return []


def check_file(path: Path) -> list[str]:
    try:
        source = path.read_text()
        tree = ast.parse(source, filename=str(path))
    except SyntaxError as exc:
        return [f"syntax error: {exc}"]
    functions = test_functions(tree)
    if not functions:
        return ["no test functions found"]
    problems = []
    imported = {
        alias.asname or alias.name
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom) and node.module == "testinfo"
        for alias in node.names
    }
    called = {
        node.func.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    if not imported & HELPERS:
        problems.append("does not import check or run_ops from testinfo")
    elif not (imported & HELPERS) & called:
        problems.append("never calls check or run_ops")
    if re.search(r"\bmark\.hint\b|\bhint\s*\(", source):
        problems.append("leftover pytest.mark.hint usage (failure hints were removed)")
    for function in functions:
        for problem in hint_problems(function) + parametrize_problems(function):
            problems.append(f"{function.name} (line {function.lineno}): {problem}")
    return problems


def stub_for(test_file: Path) -> Path:
    rel = test_file.parent.relative_to(REPO_ROOT)
    return REPO_ROOT / ".stubs" / rel.parent / f"{rel.name}.py"


def run_stubs(paths: list[Path]) -> dict[Path, list[str]]:
    """Run each test file against its blank stub; report tests that pass or fail unrecorded."""
    problems: dict[Path, list[str]] = {}
    python = REPO_ROOT / ".venv" / "bin" / "python"
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name in ("conftest.py", "testinfo.py", "pyproject.toml"):
            shutil.copy(REPO_ROOT / name, work / name)
        copies: dict[Path, Path] = {}
        for path in paths:
            stub = stub_for(path)
            if not stub.is_file():
                problems.setdefault(path, []).append(f"no blank stub at {stub.relative_to(REPO_ROOT)}")
                continue
            target = work / path.parent.relative_to(REPO_ROOT)
            shutil.copytree(path.parent, target, ignore=shutil.ignore_patterns("__pycache__", "problem.py"))
            shutil.copy(stub, target / "problem.py")
            copies[target / TEST_FILE_NAME] = path
        for copy, path in copies.items():
            proc = subprocess.run(
                [str(python if python.exists() else sys.executable), "-m", "pytest", "-q", "--tb=no",
                 "-p", "no:cacheprovider", str(copy)],
                capture_output=True, text=True, cwd=work, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"),
            )
            out = proc.stdout
            lines = out.splitlines()
            summary = lines[-1] if lines else ""
            passed = re.search(r"(\d+) passed", summary)
            if passed:
                problems.setdefault(path, []).append(f"{passed.group(1)} test(s) pass against the blank stub")
            if "error" in summary or proc.returncode not in (0, 1):
                problems.setdefault(path, []).append("pytest reported errors:\n" + out[-600:])
            for index, line in enumerate(lines):
                if UNRECORDED in line:
                    name = lines[index - 2] if index >= 2 else "?"
                    problems.setdefault(path, []).append(f"{name}: failed without a recorded check()/run_ops() call")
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
    stubs = "--stubs" in argv
    paths = collect([arg for arg in argv if arg != "--stubs"])
    found: dict[Path, list[str]] = {}
    for path in paths:
        problems = check_file(path) if path.is_file() else [f"not found: {path}"]
        if problems:
            found[path] = problems
    if stubs:
        for path, problems in run_stubs([p for p in paths if p.is_file()]).items():
            found.setdefault(path, []).extend(problems)
    for path, problems in found.items():
        print(path.relative_to(REPO_ROOT) if REPO_ROOT in path.parents else path)
        for problem in problems:
            print(f"  {problem}")
    print(f"{len(paths) - len(found)}/{len(paths)} test files pass the checks")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
