# offline-leetcode

Offline Python practice repo: LeetCode problems in `leetcode/<topic>/<NNNN-slug>/` (ships with the free NeetCode 150 problems), company OA prep in `oa-prep/<company>/<NN-slug>/`, and project-based / original problems in `project-based/<NN-slug>/`.

## Problem folder layout

- `problem.py` - user's solution only: header comment with run and `rst` reset commands, `class Solution`, then an `if __name__ == "__main__":` debug block with Example 1 commented out (each `# print(...)` followed by a `# # expected: ...` line; ends in `pass`; the user writes their own debug code there). Never put tests here.
- `test_problem.py` - pytest tests; imports via `from problem import Solution` (plus any other classes it needs). Every call into the solution goes through `testinfo.check(call, expected, inputs=..., valid=..., note=...)` or, for design classes, `testinfo.run_ops(Cls, ops, args, expected)` with LeetCode-style lists. They record INPUT, EXPECTED and OUTPUT, which `conftest.py` prints as the "test info" section when a test fails. Literal parametrize cases use `pytest.param(..., id=...)` and carry an expected column. No failure hints (no `pytest.mark.hint`, no likely-cause docstring lines). `python3 scripts/check_tests.py [--stubs] [paths]` checks the format; `--stubs` also runs the tests against the blank stubs to confirm every failure is recorded.
- `problem-description.md`, `solution.md`, `preface.md` - reference docs.

## Running tests

- `scripts/run <selector> [pytest flags]` from repo root (`run` when `.venv` is activated; `.venv/bin/run` and `.venv/bin/rst` symlink to `scripts/`) (selector: number, folder name, `company/N`, company acronym + number like `abc 1`, `pb N` for project-based, or path). Uses `.venv/bin/python`. `-d` runs `problem.py` directly (its `__main__` block) with the repo root on `PYTHONPATH`.
- `scripts/rst <selector>... | --all [-y]` resets `problem.py` files to their blank starters (asks for confirmation; same selectors as `run`).
- `debug_helpers.py` (root) - builders used by the commented debug blocks (`build_list`, `build_tree`, `find_node`, etc.).
- Full suite: `.venv/bin/python -m pytest` (testpaths: `leetcode`, `oa-prep`, `project-based`). Unsolved stubs fail by design (`NotImplementedError`).
- Root `conftest.py` swaps `sys.path`/`sys.modules["problem"]` per test module so each test file imports its sibling `problem.py`, adds the repo root to `sys.path` (for `testinfo.py`), and prints the test info section before pytest's FAILURES section so the traceback comes underneath. `pyproject.toml` passes `-rN` to drop pytest's short test summary. Keep both when changing pytest config. `scripts/run` passes `--tb=short` unless the user gives a `--tb` flag.

## Dashboard

- `dashboard/`: Vite + React + TypeScript app; `server/plugin.ts` serves the `/api` routes from the same Vite dev server (port 5317). Start with `dash` (`scripts/dash`) or `cd dashboard && npm run dev`. Verify changes with `npm run typecheck` and `npm run build` in `dashboard/`.
- The problem list comes from scanning the folders: title from line 1 and difficulty from line 3 of `problem-description.md`, OA acronyms from `oa-prep/<company>/company.json`. Keep those formats when adding problems.
- Progress is an append-only event log at `.tracker/events.jsonl` (gitignored, local only), written by `scripts/progress.py` (called from `run` after a full passing run) and by the dashboard. Undo appends a `remove` event targeting a completion id; replay (both sides) skips removed completions. Problem keys are `leetcode/<NNNN-slug>`, `oa-prep/<company>/<NN-slug>`, `project-based/<NN-slug>`; `problem_key()` in `scripts/progress.py` and `scanRepo()` in `dashboard/server/repo.ts` must agree. Never write to a user's real log when testing; set `TRACKER_DIR` to a scratch directory for the dashboard.

## Rules

- Do not modify code in `problem.py` files unless asked; they contain the user's in-progress work.
- No linter is configured; verify changes with pytest and `scripts/run`.
- `archive/` (holds `plan.md`) is local and gitignored.
- Each OA company folder declares its acronym in `oa-prep/<company>/company.json` (`{"acronym": "abc"}`); `scripts/run` and the dashboard read it from there. When adding a new `oa-prep/` company, propose an acronym and confirm it with the user before adding it. Each OA `problem.py` header lists `run <acronym> <N>` first.
- Add new problems with the `add-problem` skill (`.agents/skills/add-problem/`). New problems need the same header and a commented Example 1 `__main__` block, and the blank version must be stored in `.stubs/`; the skill's `verify --snapshot` checks and does both.
- The project-based shortcut is `PROJECT_SHORTCUT = "pb"` in `scripts/run`.
- Blank stubs for `rst` live in `.stubs/`, one file per problem mirroring its folder (`.stubs/leetcode/<topic>/<NNNN-slug>.py`). When adding a problem or changing a stub's header/signature, update it (`python3 scripts/stubs.py snapshot <path/to/problem.py>` on a blank file).

## Upstream and downstream copies

- The public repo (github.com/brandon-saunders/offline-leetcode) is the upstream: tooling (`scripts/`, `dashboard/`, `conftest.py`, `debug_helpers.py`, `.agents/skills/`, `README.md`, `AGENTS.md`) and the NeetCode 150 problems. Private copies add their own problem folders and pull upstream changes with `scripts/sync-upstream`.
- In a copy with an `upstream` remote, make tooling and dashboard changes in the public repo first, unless the user says otherwise. Editing shared files downstream causes merge conflicts later.
- Keep copy-specific data out of shared files: new problems go in their own folders, stubs in their own `.stubs/` files, and acronyms in `company.json`. Never put OA prep, project-based, or solved `problem.py` files in the public repo.
