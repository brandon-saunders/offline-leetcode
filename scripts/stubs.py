#!/usr/bin/env python3
"""Blank-starter storage for `rst` and the add-problem skill.

Each problem's blank problem.py lives in its own file under `.stubs/`, mirroring the problem's folder:

    leetcode/1d-dp/0070-climbing-stairs/problem.py  ->  .stubs/leetcode/1d-dp/0070-climbing-stairs.py

One file per problem (instead of one shared file) means adding problems never touches a file
that other copies of the repo also edit, so pulling updates from upstream merges cleanly.

Usage:
    python3 scripts/stubs.py snapshot PATH...   # Store each blank problem.py as its stub

Every stub must have this shape (checked before applying or storing):
    # Run the tests from the repo root:    <- run/reset commands header, kept on reset
    #   run ...
    #
    # Reset the problem (asks for confirmation):
    #   rst ...
    ...
    class Solution: ... raise NotImplementedError

    if __name__ == "__main__":
        # ...                               <- suggested Example 1, all commented out
        pass
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STUBS_DIR = REPO_ROOT / ".stubs"

HEADER_START = "# Run the tests from the repo root:\n"
MAIN_BLOCK = re.compile(r'\n\nif __name__ == "__main__":\n(?:    #.*\n)+    pass\n\Z')


def stub_problems(text: str) -> list[str]:
    """Return what is wrong with a stub's shape (empty if it is a valid blank stub)."""
    problems = []
    if not text.startswith(HEADER_START) or "#   run " not in text.split("\n\n", 1)[0]:
        problems.append("missing the run-commands comment block at the top")
    elif "#   rst " not in text.split("\n\n", 1)[0]:
        problems.append("comment block at the top is missing the `rst` reset commands")
    if not MAIN_BLOCK.search(text):
        problems.append("missing the `__main__` block (commented Example 1, ending in `pass`) at the bottom")
    if "raise NotImplementedError" not in text:
        problems.append("has no `raise NotImplementedError` (not a blank stub?)")
    return problems


def rel(path: Path) -> str:
    """Repo-relative posix path of a problem.py, e.g. `leetcode/1d-dp/0070-climbing-stairs/problem.py`."""
    return path.resolve().relative_to(REPO_ROOT).as_posix()


def stub_file(target: str) -> Path:
    """Stub location for a repo-relative problem.py path."""
    return STUBS_DIR / (str(Path(target).parent) + ".py")


def load_stub(target: str) -> str | None:
    file = stub_file(target)
    return file.read_text() if file.is_file() else None


def all_targets() -> list[str]:
    """Repo-relative problem.py paths of every stored stub."""
    if not STUBS_DIR.is_dir():
        return []
    return sorted(f"{p.relative_to(STUBS_DIR).with_suffix('').as_posix()}/problem.py" for p in STUBS_DIR.rglob("*.py"))


def save_stub(target: str, text: str) -> None:
    file = stub_file(target)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)


def cmd_snapshot(args: list[str]) -> int:
    texts = {rel(REPO_ROOT / arg): (REPO_ROOT / arg).read_text() for arg in args}
    invalid = {t: stub_problems(text) for t, text in texts.items() if stub_problems(text)}
    if invalid:
        print("Not a valid blank stub; nothing was stored:", file=sys.stderr)
        for target, problems in invalid.items():
            print(f"  {target}: {'; '.join(problems)}", file=sys.stderr)
        return 1
    for target, text in texts.items():
        save_stub(target, text)
        print(f"Stored stub for {target}")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[0] != "snapshot":
        print(__doc__.strip(), file=sys.stderr)
        return 2
    return cmd_snapshot(argv[1:])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
