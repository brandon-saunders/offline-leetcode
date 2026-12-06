---
name: add-problem
description: Add a new practice problem to this repo - a LeetCode problem (by number, title, slug, or URL), an OA prep problem for a company, or a project-based / original problem. Creates problem-description.md, preface.md, solution.md, problem.py (run-commands header + commented Example 1 debug block), test_problem.py, and the blank stub in .stubs/.
---

# Add a problem

Helper script (run from the repo root):

```sh
python3 .agents/skills/add-problem/scripts/add_problem.py <command> ...
```

| Command | Purpose |
| --- | --- |
| `lookup QUERY` | Find a LeetCode problem by number, title, slug, or URL. Prints number, title, difficulty, folder name, whether it is already in the repo, NeetCode topic, Python signature, example inputs, and the statement. |
| `next oa COMPANY_FOLDER` / `next pb` | Next free two-digit folder number. |
| `header FOLDER` | The exact run/reset commands comment block for the top of `problem.py`. |
| `verify FOLDER --reference SOLVED.py [--snapshot]` | Checks the finished folder (see step 4), including the test file format from `scripts/check_tests.py` and that every blank-stub failure records its INPUT, EXPECTED and OUTPUT. `--snapshot` stores the blank stub in `.stubs/` (used by `rst`) when every check passes. |

## 1. Get the problem

- If the user gave no problem, ask which problem they want to add (free-form question). Do not guess.
- Decide the destination:
  - **LeetCode**: a number, LeetCode title/slug, or leetcode.com URL.
  - **OA prep**: the user mentions a company / online assessment, or pastes an OA question.
  - **Project-based**: the user's own idea or a project-style problem.
  - If it is unclear which one, ask.

## 2. Pin down the problem

### LeetCode

1. Run `lookup <query>`. If it prints `MULTIPLE`, ask the user which one, with the candidates as options. If the lookup fails (offline, blocked), use `web_search` / `fetch_content`.
2. If `already in repo` lists a folder, tell the user and stop.
3. Confirm with the user before doing anything else: ask "Is this the problem you want?" showing `<N>. <Title> (<Difficulty>)` and a one-sentence summary, with Yes / No options. If No, ask which problem they meant.
4. Premium problems have no statement in the lookup. Find it with `web_search`, and say in the confirmation that it is a premium problem.
5. Pick the topic folder automatically (no confirmation):
   - Use the `neetcode topic` from the lookup when it is present.
   - Otherwise pick the best fit among the existing folders under `leetcode/`, based on the intended optimal approach and the LeetCode tags (e.g. `design` for "implement this class" problems). Never create a new topic folder.
6. Folder: `leetcode/<topic>/<NNNN-slug>/` (the `folder name` from the lookup).

### OA prep

1. Get the company and the full question. If the question is incomplete, draft the missing parts and get approval, as for project-based problems below.
2. If the company has no folder under `oa-prep/`:
   - Propose a short lowercase acronym (e.g. `abc`) that does not collide with an existing acronym or `pb`, and confirm it with the user.
   - Then create `oa-prep/<company>/company.json` containing `{"acronym": "<acronym>"}`. `run`, `rst`, and the dashboard read it from there; do not edit `scripts/run`, `README.md`, or `AGENTS.md`.
3. Folder: `oa-prep/<company>/<NN-slug>/`, with `NN` from `next oa <company>`.

### Project-based

1. Draft a spec and show it in your message:
   - title and slug, difficulty
   - exact signature (`class Solution` method, or a design class with its methods)
   - input/output format and constraints
   - rules for ties, ordering, edge cases, and invalid input
   - 2-3 examples with outputs
2. Ask the user to approve or adjust it, and iterate until they approve. Do not create files before approval.
3. Folder: `project-based/<NN-slug>/`, with `NN` from `next pb`.

## 3. Write the five files

Before writing each file, read the same file in two existing problems and match their structure, heading levels, and tone. Use problems from the same topic for LeetCode, and existing `oa-prep/*/*` or `project-based/*` problems for OA and project-based problems (if there are none, follow the section lists below).

- **`problem-description.md`**
  - Layout: `# <N>. <Title>`, the difficulty line, the statement, `### Example 1`, `### Example 2`, ... (`**Input:**`, `**Output:**`, optional `**Explanation:**`), `## Constraints`, and an optional `## Follow-up`.
  - Write the statement in your own words; never paste LeetCode's text verbatim.
  - It must work offline with no images or links. Describe figures with tables or mermaid, as other descriptions do.
  - State "any order" / "any valid answer" rules explicitly.
- **`preface.md`**
  - The same 10 numbered sections every existing preface has (1. Prerequisites & Core Concepts ... 10. Recall Check), under the `> **Topic:** ... · **Difficulty:** ... · **Core Pattern:** ...` line.
  - Section 9 lists only problems that exist in this repo, with `run` shortcuts that you have checked actually work.
- **`solution.md`**
  - LeetCode: `# Solution: <Title>`, `## Baseline`, `## Complexity`, `## Code` (collapsible `<details>` blocks from brute force to optimized, each ending with `# Time:` / `# Space:` comments), and an optional `## Bonus`.
  - OA / project-based: `## Hints`, `## Baseline`, `## Key Insight & Algorithm`, `## Worked Trace`, `## Complexity`, `## Code`, `## Similar LeetCode Problems`.
- **`problem.py`**: the user's blank starter, in this exact order.
  1. The output of `header <folder>`, unchanged, then one blank line.
  2. Imports the signature needs, and any provided helper classes (`ListNode`, `TreeNode`, `Node`, ...). Copy those definitions from an existing problem of the same kind.
  3. The class with LeetCode's Python signature, modernized: `list[int]` (not `List[int]`), `X | None` (not `Optional`), and `from __future__ import annotations` when needed. Every method body is `raise NotImplementedError`.
  4. Two blank lines, then the debug block. It holds Example 1 only, with every line commented except the `if` line and the final `pass` (no `# Example 1:` label line):

     ```python
     if __name__ == "__main__":
         # print(Solution().compress(...))
         # # expected: 6
         pass
     ```

     - For each checked value, write a `# print(...)` line followed by a `# # expected: <Python literal>` line (double-commented, so toggling the whole block keeps it a comment). Add `(any order)` / `(any valid order)` when the description allows it.
     - In-place problems call the method, then print the mutated argument.
     - Design classes make one call per line.
     - Linked list, tree, and node problems use `debug_helpers.py` (`build_list`, `list_values`, `build_tree`, `tree_values`, `find_node`, ...).
- **`test_problem.py`**
  - `from problem import ...`, importing only names that `problem.py` defines.
  - Cover:
    - every description example
    - boundary and edge cases from the constraints
    - a deterministic randomized test against a brute-force oracle written in the test file (`random.Random(<problem number>)`)
    - a large input near the constraint limits when feasible
  - Normalize order when any order is allowed, and `deepcopy` inputs that the solution may mutate.
  - Test behavior only, never implementation details. It must run in under 5 seconds against an efficient solution.
  - Test info (printed by `conftest.py` when a test fails; read `testinfo.py` and match existing test files such as `leetcode/arrays-and-hashing/0001-two-sum/test_problem.py` and `leetcode/stack/0155-min-stack/test_problem.py`):
    - Every call into the solution goes through `check(call, expected, inputs={...})` from `testinfo`, or `run_ops(Cls, ops, args, expected)` for design classes (LeetCode-style operation lists; every op runs even after a mismatch). Never assert on solution output directly.
    - `expected` is the real answer (a parametrize column for literal cases, or the oracle's result). When several answers are valid, pass one as `expected`, accept the rest with `valid=` (asserts with short factual messages about what is wrong with the output), and state the rule in `note=`.
    - `inputs` uses the method's parameter names and the original argument values. In-place problems return the mutated argument from `call`.
    - Every test function has a one-paragraph docstring saying what it covers (`Examples: ...`, `Edge cases: ...`, `Brute-force check: ...`, `Performance: ...`). No failure hints: no likely-cause lines, no `pytest.mark.hint`.
    - Literal parametrize cases use `param(..., id="kebab-id")` (`example-1`, `empty`, `max-length`, ...) with `from pytest import param`.

## 4. Verify (required)

1. Write the solved version of `problem.py` (the optimized solution from `solution.md`, plus the same helper classes) to a temp file outside the repo, e.g. `/tmp/add-problem/<folder-name>/reference.py`.
2. Run `verify <folder> --reference <that file> --snapshot`.
3. Fix every `FAIL` and rerun until all checks pass. Fix the real bug, which may be in the tests, the reference, the description, or the example. Never weaken a correct test to make it pass.
4. Compare any `MANUAL` example lines by hand.
5. Never modify other problems' files. Do not commit.

## 5. Report

Tell the user:

- the folder path
- the run commands (e.g. `run 443`, `run 443 -d`)
- the topic chosen, and why when it did not come from NeetCode
- the number of tests
- that `verify` passed
