#!/usr/bin/env python3
"""Helpers for the add-problem skill. Run from anywhere; paths are repo-relative.

Usage:
    add_problem.py lookup QUERY            # Find a LeetCode problem by number, title, slug, or URL
    add_problem.py next oa COMPANY_FOLDER  # Next free folder number for an OA company (e.g. 04)
    add_problem.py next pb                 # Next free folder number for project-based/
    add_problem.py header FOLDER           # Print the run-commands header for a problem folder
    add_problem.py verify FOLDER --reference SOLVED.py [--snapshot]
                                           # Check a finished folder against a solved reference;
                                           # with --snapshot, store the blank stub in .stubs/ if all checks pass
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_DIR.parent.parent.parent
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"
PROBLEM_FILES = ("problem.py", "test_problem.py", "problem-description.md", "preface.md", "solution.md")

LEETCODE_GRAPHQL = "https://leetcode.com/graphql"
NEETCODE_DATA = "https://raw.githubusercontent.com/neetcode-gh/leetcode/main/.problemSiteData.json"
NEETCODE_TOPICS = {
    "Arrays & Hashing": "arrays-and-hashing",
    "Two Pointers": "two-pointers",
    "Sliding Window": "sliding-window",
    "Stack": "stack",
    "Binary Search": "binary-search",
    "Linked List": "linked-list",
    "Trees": "trees",
    "Tries": "tries",
    "Heap / Priority Queue": "heap-and-priority-queue",
    "Backtracking": "backtracking",
    "Graphs": "graphs",
    "Advanced Graphs": "advanced-graphs",
    "1-D Dynamic Programming": "1d-dp",
    "2-D Dynamic Programming": "2d-dp",
    "Greedy": "greedy",
    "Intervals": "intervals",
    "Math & Geometry": "math-and-geometry",
    "Bit Manipulation": "bit-manipulation",
}


def load_module(name: str, path: Path):
    loader = SourceFileLoader(name, str(path))
    module = module_from_spec(spec_from_loader(name, loader))
    loader.exec_module(module)
    return module


RUN = load_module("_run_script", REPO_ROOT / "scripts" / "run")
STUBS = load_module("_stubs_lib", REPO_ROOT / "scripts" / "stubs.py")
CHECKS = load_module("_check_tests", REPO_ROOT / "scripts" / "check_tests.py")
PYTHON = str(VENV_PYTHON if VENV_PYTHON.exists() else sys.executable)


# --- lookup -----------------------------------------------------------------------------------

def graphql(query: str, variables: dict) -> dict:
    request = urllib.request.Request(
        LEETCODE_GRAPHQL,
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Content-Type": "application/json", "Referer": "https://leetcode.com", "User-Agent": "offline-leetcode"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)["data"]


def search(keywords: str) -> list[dict]:
    query = """query q($f: QuestionListFilterInput) {
      questionList(categorySlug: "", limit: 20, skip: 0, filters: $f) {
        data { questionFrontendId title titleSlug difficulty isPaidOnly }
      }
    }"""
    return graphql(query, {"f": {"searchKeywords": keywords}})["questionList"]["data"]


def details(slug: str) -> dict:
    query = """query q($s: String!) {
      question(titleSlug: $s) {
        questionFrontendId title titleSlug difficulty isPaidOnly content
        topicTags { name } codeSnippets { langSlug code } exampleTestcaseList
      }
    }"""
    return graphql(query, {"s": slug})["question"]


def html_to_text(content: str) -> str:
    text = re.sub(r"<pre>(.*?)</pre>", lambda m: "\n```\n" + m.group(1).strip() + "\n```\n", content, flags=re.S)
    replacements = [
        (r"</?code>", "`"), (r"</?strong>", "**"), (r"</?b>", "**"), (r"</?em>", "*"),
        (r"<sup>(.*?)</sup>", r"^\1"), (r"<li>", "- "), (r"</li>|</p>|<br\s*/?>", "\n"),
        (r"<img[^>]*src=\"([^\"]+)\"[^>]*>", r"[image: \1]"), (r"<[^>]+>", ""),
    ]
    for pattern, repl in replacements:
        text = re.sub(pattern, repl, text, flags=re.S)
    text = html.unescape(text).replace("\xa0", " ")
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def existing_leetcode(number: int) -> list[str]:
    return [p.relative_to(REPO_ROOT).as_posix() for p in sorted(RUN.LEETCODE_DIR.glob(f"*/{number:04d}-*"))]


def neetcode_topic(number: int) -> str | None:
    try:
        with urllib.request.urlopen(NEETCODE_DATA, timeout=20) as response:
            entries = json.load(response)
    except Exception as exc:  # noqa: BLE001 - informational only
        return f"(NeetCode data unavailable: {exc})"
    for entry in entries:
        code = entry.get("code", "")
        if code.split("-", 1)[0].isdigit() and int(code.split("-", 1)[0]) == number:
            pattern = entry.get("pattern")
            return f"{NEETCODE_TOPICS.get(pattern, '?')}  (NeetCode pattern: {pattern})"
    return None


def cmd_lookup(args: list[str]) -> int:
    raw = " ".join(args).strip()
    if not raw:
        print("lookup needs a problem number, title, slug, or URL", file=sys.stderr)
        return 2
    url_slug = re.search(r"leetcode\.com/problems/([a-z0-9-]+)", raw)
    try:
        if url_slug:
            candidates = [details(url_slug.group(1))]
        else:
            keywords = raw.replace("-", " ") if re.fullmatch(r"[a-z0-9-]+", raw) and "-" in raw else raw
            results = search(keywords)
            if raw.isdigit():
                candidates = [r for r in results if r["questionFrontendId"] == str(int(raw))]
            else:
                exact = [r for r in results if r["title"].lower() == raw.lower() or r["titleSlug"] == raw.lower()]
                candidates = exact or results
    except Exception as exc:  # noqa: BLE001
        print(f"LeetCode lookup failed ({exc}). Fall back to web_search / fetch_content.", file=sys.stderr)
        return 1

    candidates = [c for c in candidates if c]
    if not candidates:
        print(f"No LeetCode problem found for {raw!r}.")
        return 1
    if len(candidates) > 1:
        print(f"MULTIPLE candidates for {raw!r} (ask the user which one):")
        for c in candidates[:10]:
            paid = "  [premium]" if c["isPaidOnly"] else ""
            print(f"  {c['questionFrontendId']}. {c['title']} ({c['difficulty']}){paid}  slug={c['titleSlug']}")
        return 0

    q = details(candidates[0]["titleSlug"])
    number = int(q["questionFrontendId"])
    print(f"FOUND {number}. {q['title']} ({q['difficulty']})")
    print(f"slug: {q['titleSlug']}")
    print(f"folder name: {number:04d}-{q['titleSlug']}")
    print(f"premium: {q['isPaidOnly']}")
    print(f"already in repo: {existing_leetcode(number) or 'no'}")
    print(f"neetcode topic: {neetcode_topic(number) or 'not in NeetCode lists (pick a topic folder yourself)'}")
    print(f"leetcode tags: {', '.join(t['name'] for t in q['topicTags'])}")
    snippet = next((s["code"] for s in q.get("codeSnippets") or [] if s["langSlug"] == "python3"), None)
    print("\n--- python3 signature ---")
    print(snippet.rstrip() if snippet else "(none: premium or unavailable)")
    print("\n--- example inputs ---")
    for case in q.get("exampleTestcaseList") or []:
        print(case.replace("\n", " | "))
    print("\n--- statement (reference only; write the description in your own words) ---")
    print(html_to_text(q["content"]) if q.get("content") else "(no content: premium or unavailable; use web_search)")
    return 0


# --- folder helpers ---------------------------------------------------------------------------

def cmd_next(args: list[str]) -> int:
    if args[:1] == ["pb"]:
        base = RUN.PROJECT_DIR
    elif len(args) == 2 and args[0] == "oa":
        base = RUN.OA_PREP_DIR / args[1]
    else:
        print("usage: next oa COMPANY_FOLDER | next pb", file=sys.stderr)
        return 2
    numbers = [int(p.name.split("-", 1)[0]) for p in base.glob("[0-9][0-9]-*") if p.is_dir()] if base.exists() else []
    print(f"{max(numbers, default=0) + 1:02d}")
    return 0


def classify(folder: Path) -> tuple[str, list[str]]:
    """Return (kind, header selectors) for a problem folder. Raises ValueError if misplaced."""
    rel = folder.resolve().relative_to(REPO_ROOT)
    parts = rel.parts
    number, _, slug = parts[-1].partition("-")
    if parts[0] == "leetcode" and len(parts) == 3 and re.fullmatch(r"\d{4}", number) and slug:
        if not (RUN.LEETCODE_DIR / parts[1]).is_dir():
            raise ValueError(f"unknown topic folder {parts[1]!r}")
        return "leetcode", [str(int(number)), parts[2]]
    if parts[0] == "oa-prep" and len(parts) == 3 and re.fullmatch(r"\d{2}", number) and slug:
        acronym = next((a for a, c in RUN.OA_COMPANY_ACRONYMS.items() if c == parts[1]), None)
        if acronym is None:
            raise ValueError(
                f"company {parts[1]!r} has no acronym in oa-prep/{parts[1]}/{RUN.COMPANY_FILE} (confirm one with the user first)"
            )
        return "oa", [f"{acronym} {int(number)}", f"{parts[1]}/{int(number)}", parts[2]]
    if parts[0] == RUN.PROJECT_DIR.name and len(parts) == 2 and re.fullmatch(r"\d{2}", number) and slug:
        return "pb", [f"{RUN.PROJECT_SHORTCUT} {int(number)}", parts[1]]
    raise ValueError(
        f"{rel} is not leetcode/<topic>/NNNN-slug, oa-prep/<company>/NN-slug, or project-based/NN-slug"
    )


def header_text(folder: Path) -> str:
    kind, selectors = classify(folder)
    flag_selector = selectors[1] if kind == "oa" else selectors[0]
    lines = ["# Run the tests from the repo root:"]
    lines += [f"#   run {s}" for s in selectors]
    lines += [
        f"#   run {flag_selector} -v               # verbose output",
        f"#   run {flag_selector} -k <test_name>   # run only matching tests",
        f"#   run {flag_selector} -d               # run this file's __main__ block (debugging)",
    ]
    comment_column = len(f"#   run {flag_selector} -k <test_name>   ")
    lines += [
        "#",
        "# Reset the problem (asks for confirmation):",
        f"#   rst {selectors[0]}",
        "#   rst --all".ljust(comment_column) + "# reset all problems",
        "# Without the .venv activated, use scripts/run and scripts/rst instead.",
    ]
    return "\n".join(lines) + "\n"


def cmd_header(args: list[str]) -> int:
    try:
        print(header_text(REPO_ROOT / args[0]), end="")
    except ValueError as exc:
        print(f"Cannot build header: {exc}", file=sys.stderr)
        return 1
    return 0


# --- verify -----------------------------------------------------------------------------------

def uncommented_example(stub: str) -> str:
    block = stub[stub.index('if __name__ == "__main__":'):]
    out = []
    for line in block.splitlines():
        if line.strip() == "pass":
            continue
        out.append("    " + line[6:] if line.startswith("    # ") else line)
    return "\n".join(out) + "\n"


CHECK_PRELUDE = '''
import re as _re

def _norm(v):
    if isinstance(v, (list, tuple)):
        return sorted((_norm(x) for x in v), key=repr)
    return v

def _check(got, expected_text):
    note = _re.search(r" \\((any order|any valid order|[^)]*)\\)$", expected_text)
    plain = expected_text[: note.start()] if note else expected_text
    try:
        expected = eval(plain)
    except Exception:
        print("MANUAL  got", repr(got), "| expected", expected_text)
        return
    if got == expected or (isinstance(got, float) and isinstance(expected, (int, float)) and abs(got - expected) < 1e-5):
        print("OK      ", repr(got))
    elif note and "order" in note.group(1) and _norm(got) == _norm(expected):
        print("OK      ", repr(got), "(order differs, allowed)")
    else:
        print("MISMATCH got", repr(got), "| expected", expected_text)
'''


def to_checks(code: str) -> str:
    return re.sub(
        r"^(\s*)print\((.*)\)\n\s*# expected: (.*)$",
        lambda m: f"{m.group(1)}_check({m.group(2)}, {m.group(3)!r})",
        code,
        flags=re.M,
    )


def junit_counts(xml_path: Path) -> tuple[int, list[str], list[str]]:
    root = ET.parse(xml_path).getroot()
    total, failures, errors = 0, [], []
    for case in root.iter("testcase"):
        total += 1
        for tag, bucket in (("failure", failures), ("error", errors)):
            node = case.find(tag)
            if node is not None:
                bucket.append(f"{case.get('name')}: {(node.get('message') or '').splitlines()[0][:160]}")
    return total, failures, errors


def cmd_verify(args: list[str]) -> int:
    if len(args) < 3 or args[1] != "--reference":
        print("usage: verify FOLDER --reference SOLVED.py [--snapshot]", file=sys.stderr)
        return 2
    folder = (REPO_ROOT / args[0]).resolve()
    reference = Path(args[2]).resolve()
    snapshot = "--snapshot" in args[3:]
    results: list[tuple[bool, str]] = []

    def check(ok: bool, message: str) -> bool:
        results.append((ok, message))
        return ok

    try:
        kind, selectors = classify(folder)
        check(True, f"folder location ({kind})")
    except ValueError as exc:
        check(False, f"folder location: {exc}")
        return report(results)

    missing = [name for name in PROBLEM_FILES if not (folder / name).is_file()]
    if not check(not missing, f"required files{': missing ' + ', '.join(missing) if missing else ''}"):
        return report(results)
    check(REPO_ROOT not in reference.parents, "reference solution lives outside the repo")

    stub = (folder / "problem.py").read_text()
    problems = STUBS.stub_problems(stub)
    check(not problems, "problem.py stub shape" + (f": {'; '.join(problems)}" if problems else ""))
    expected_header = header_text(folder)
    check(stub.startswith(expected_header + "\n"), "run-commands header matches `header` output (followed by a blank line)")

    test_problems = CHECKS.check_file(folder / "test_problem.py")
    check(not test_problems, "test file format (testinfo helpers, case ids, no hints)" + "".join(f"\n        {p}" for p in test_problems[:8]))

    for selector in selectors:
        matches = RUN.find_problems(selector.replace(" ", "/", 1) if " " in selector else selector)
        check(matches == [folder / "problem.py"], f"`run {selector}` resolves to this problem only")

    env = dict(os.environ, PYTHONPATH=str(REPO_ROOT))
    proc = subprocess.run([PYTHON, str(folder / "problem.py")], capture_output=True, text=True, env=env, cwd=REPO_ROOT)
    check(proc.returncode == 0, "blank problem.py runs with -d (commented example)" + ("" if proc.returncode == 0 else f": {proc.stderr.strip().splitlines()[-1:]}"))

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        xml = tmp_path / "stub.xml"
        proc = subprocess.run(
            [PYTHON, "-m", "pytest", "-q", "--tb=no", "-p", "no:cacheprovider", str(folder / "test_problem.py"), f"--junitxml={xml}"],
            capture_output=True, text=True, cwd=REPO_ROOT,
        )
        unrecorded = proc.stdout.count(CHECKS.UNRECORDED)
        check(not unrecorded, f"blank stub: every failure records INPUT/EXPECTED/OUTPUT via check()/run_ops()"
              + (f" ({unrecorded} failure(s) did not)" if unrecorded else ""))
        if xml.exists():
            total, failures, errors = junit_counts(xml)
            not_impl = [f for f in failures if "NotImplementedError" not in f]
            check(total > 0 and not errors and not not_impl and len(failures) == total,
                  f"blank stub: {total} tests collected, all fail with NotImplementedError"
                  + "".join(f"\n        {e}" for e in (errors + not_impl)[:5]))
        else:
            check(False, "blank stub: pytest produced no report (collection crashed?)")

        solved = reference.read_text()
        if 'if __name__ == "__main__":' in solved:
            solved = solved[: solved.index('if __name__ == "__main__":')]
        check("raise NotImplementedError" not in solved, "reference has no `raise NotImplementedError` left")

        work = tmp_path / "work" / folder.name
        shutil.copytree(folder, work, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(REPO_ROOT / "conftest.py", tmp_path / "work" / "conftest.py")
        shutil.copy(REPO_ROOT / "testinfo.py", tmp_path / "work" / "testinfo.py")
        (work / "problem.py").write_text(solved)
        xml = tmp_path / "ref.xml"
        proc = subprocess.run(
            [PYTHON, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--import-mode=importlib",
             f"--rootdir={tmp_path / 'work'}", str(work / "test_problem.py"), f"--junitxml={xml}", "--durations=0"],
            capture_output=True, text=True, cwd=tmp_path / "work",
        )
        if xml.exists():
            total, failures, errors = junit_counts(xml)
            seconds = float(ET.parse(xml).getroot().find("testsuite").get("time", "0"))
            check(total > 0 and not failures and not errors,
                  f"reference solution: {total - len(failures) - len(errors)}/{total} tests pass in {seconds:.2f}s"
                  + "".join(f"\n        {e}" for e in (failures + errors)[:5]))
            check(seconds < 5, f"test file runs fast enough ({seconds:.2f}s, limit 5s)")
        else:
            check(False, "reference solution: pytest produced no report\n" + proc.stdout[-800:])

        example = tmp_path / "example.py"
        example.write_text(solved.rstrip() + "\n\n" + CHECK_PRELUDE + "\n" + to_checks(uncommented_example(stub)))
        proc = subprocess.run([PYTHON, str(example)], capture_output=True, text=True, env=env, cwd=REPO_ROOT)
        lines = proc.stdout.strip().splitlines()
        mismatches = [l for l in lines if l.startswith("MISMATCH")]
        manual = [l for l in lines if l.startswith("MANUAL")]
        ok = proc.returncode == 0 and not mismatches
        detail = "".join(f"\n        {l}" for l in mismatches + manual)
        if proc.returncode != 0:
            detail += f"\n        {proc.stderr.strip().splitlines()[-1:]}"
        check(ok, f"uncommented Example 1 runs against the reference ({len(lines)} output lines)" + detail)

    code = report(results)
    if code == 0 and snapshot:
        STUBS.cmd_snapshot([str((folder / "problem.py").relative_to(REPO_ROOT))])
    elif snapshot:
        print("Stub NOT stored because some checks failed.")
    return code


def report(results: list[tuple[bool, str]]) -> int:
    for ok, message in results:
        print(f"{'PASS' if ok else 'FAIL'}  {message}")
    failed = sum(not ok for ok, _ in results)
    print(f"\n{len(results) - failed} passed, {failed} failed")
    return 1 if failed else 0


def main(argv: list[str]) -> int:
    commands = {"lookup": cmd_lookup, "next": cmd_next, "header": cmd_header, "verify": cmd_verify}
    if not argv or argv[0] not in commands:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    return commands[argv[0]](argv[1:])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
