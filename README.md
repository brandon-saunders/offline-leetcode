# Offline LeetCode

Practice LeetCode problems in Python without a connection. The repo ships with the NeetCode 150 (the 143 problems that are free on LeetCode), each with a description, a preface on the core concepts, a solution walkthrough, and a pytest suite. You can add your own LeetCode, online assessment (OA), and project-based problems.

Pick a folder under `leetcode/`, read `problem-description.md`, and work in `problem.py`. Open `solution.md` when you want hints or a walkthrough.

## Setup

With Python 3.11 or newer, set up pytest once while online:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

Optionally put the commands on the activated `.venv` with symlinks (run from the repo root):

```sh
for cmd in run rst dash sync-upstream; do ln -sfn "$PWD/scripts/$cmd" ".venv/bin/$cmd"; done
```

Without the symlinks, or without activating `.venv`, use `scripts/run`, `scripts/rst`, and so on.

## Running problems

Run one problem's tests from the repo root, even offline:

```sh
run 0041
run 41
run first-missing
run 41 -k examples
run acme/1         # OA prep: company folder and problem number
run abc 1          # OA prep: company acronym and problem number
run pb 1           # project-based problem 01
run 41 -d          # debug: run problem.py itself instead of the tests
```

You can pass a problem number with or without leading zeros (`run 74`), a partial slug (`run search-a-2d`), or extra pytest flags (`run 74 -v`). OA prep problems live in `oa-prep/<company>/<NN-slug>/`, and each company folder can declare a short acronym in `oa-prep/<company>/company.json` (`{"acronym": "abc"}`) so `run abc 1` runs its first problem. Project-based and original problems live in `project-based/<NN-slug>/` and use the `pb` shortcut (`run pb 1`; `run pb` lists them). Each problem folder keeps your solution in `problem.py` and its tests in `test_problem.py`. You can also run any `test_problem.py` directly with `.venv/bin/python`.

`run` stops at the first failing test and prints a "test info" section with that test's INPUT, EXPECTED and OUTPUT: the arguments your solution got, the answer the test wanted, and what your solution returned (or the exception it raised). For a design class (Min Stack, LRU Cache, ...), every operation still runs after the first wrong one, so you see the full output list next to the expected list. Values too large to print, such as 10,000-element inputs in performance tests, are left out. The section then shows where expected and output first differ, and for a design class, the steps around the first wrong one. The traceback comes after the test info (short by default; `run 74 --tb=long` for the full one).

To debug with `print()`, add your own code to the `if __name__ == "__main__":` block at the bottom of `problem.py` and run `run <problem> -d`. The block starts with Example 1 from the description commented out, with each expected output on its own `# # expected:` line below the `print`; uncomment it to use it. Linked list, tree, and other node-based problems use small builders from `debug_helpers.py`.

## Dashboard

A local dashboard (`dashboard/`) tracks progress across every problem: stats, a lifecycle tracker (Not Started, Learning, In Review, Last Check, Down Cold) with review due dates, and a page per problem that renders its `problem-description.md`, `preface.md`, and `solution.md`. It needs Node.js 20.19+ or 22.12+; dependencies install on the first run.

```sh
dash               # http://localhost:5317 (or: cd dashboard && npm run dev)
dash --open        # also open the browser
```

Every full passing `run` logs a completion, and an open dashboard updates itself. Passes of the same problem within 30 minutes count once, and runs with test-selection flags such as `-k` are not logged. Add `--no-track` to skip logging (`run 41 --no-track`). Each completion advances a problem one stage (Not Started, Learning, In Review, Last Check, Down Cold); completions of a Down Cold problem keep it there. Stages can also be set by hand from the dashboard. To undo a completion, use Undo on the toast the dashboard shows after a completion (logged by hand or by `run` while it is open), or remove it from the problem page's History. The log keeps the entry and the dashboard ignores it. Progress lives only on this machine in `.tracker/events.jsonl` (gitignored), one JSON event per line.

## Adding problems

Use the `add-problem` agent skill (`/skill:add-problem 443`, `/skill:add-problem String Compression`, or describe an OA question or your own problem). It writes all five files, checks them against a reference solution, and stores the blank starter in `.stubs/`.

## Resetting problems

To reset a problem to its blank starter (keeps the comment header and the commented example; asks for confirmation):

```sh
rst 443            # one problem; same selectors as run (rst abc 2, rst pb 1, ...)
rst 443 75         # several problems
rst --all          # every problem
rst 443 -y         # skip the confirmation
```

Blank starters live in `.stubs/`, one file per problem.

## Keeping your own copy up to date

To keep your own problems and solutions in a separate (for example private) repo and still get updates to the dashboard and scripts:

```sh
git clone https://github.com/brandon-saunders/offline-leetcode.git my-leetcode
cd my-leetcode
git remote rename origin upstream
git remote set-url --push upstream NO_PUSH      # never push your problems here by accident
git remote add origin <your own repo URL>
git push -u origin main
```

Commit your work to your own repo as usual. To pull in upstream updates:

```sh
sync-upstream      # or scripts/sync-upstream
```

Problems you add live in their own folders, with their stubs in their own `.stubs/` files and OA acronyms in `company.json`, so upstream updates merge without conflicts. Avoid editing shared files (`scripts/`, `dashboard/`, `conftest.py`, `debug_helpers.py`, `.agents/skills/`) in your copy; send those changes upstream instead.
