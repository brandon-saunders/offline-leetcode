"""Local progress log shared by `run` and the dashboard.

Progress lives in `.tracker/events.jsonl` at the repo root (gitignored, never committed).
Each line is one JSON event; the dashboard replays them to derive stages and history:

    {"id": "...", "ts": "2026-12-02T14:03:11-05:00", "type": "complete", "problem": "<key>", "source": "run"}
    {"id": "...", "ts": "...", "type": "stage", "problem": "<key>", "stage": 2}
    {"id": "...", "ts": "...", "type": "remove", "problem": "<key>", "target": "<completion id>"}

A "remove" event undoes a completion (from the dashboard); replay skips the removed completion.

Problem keys are repo-relative folder paths, minus the topic folder for LeetCode problems
(so moving a LeetCode problem between topics keeps its history):

    leetcode/0042-trapping-rain-water
    oa-prep/acme/01-some-problem
    project-based/01-some-project
"""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
EVENTS_FILE = REPO_ROOT / ".tracker" / "events.jsonl"

# Passing runs of the same problem closer together than this count once
MIN_COMPLETION_GAP = timedelta(minutes=30)


def problem_key(problem_dir: Path) -> str:
    parts = problem_dir.resolve().relative_to(REPO_ROOT).parts
    if parts[0] == "leetcode":
        return f"leetcode/{parts[-1]}"
    return "/".join(parts)


def _read_events() -> list[dict]:
    if not EVENTS_FILE.is_file():
        return []
    events = []
    for line in EVENTS_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue  # skip a torn or hand-mangled line instead of failing the run
    return events


def _completions(key: str) -> list[datetime]:
    """Timestamps of a problem's completions that still count (not undone)."""
    events = _read_events()
    removed = {event.get("target") for event in events if event.get("type") == "remove"}
    return [
        datetime.fromisoformat(event["ts"])
        for event in events
        if event.get("type") == "complete" and event.get("problem") == key and event.get("id") not in removed
    ]


def _append(event: dict) -> None:
    EVENTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    # One write per event in append mode, so concurrent writers (run, dashboard) never clobber each other
    with EVENTS_FILE.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(event, separators=(",", ":")) + "\n")


def record_completion(problem_dir: Path, source: str = "run") -> str:
    """Log a completion for a problem unless one was logged within MIN_COMPLETION_GAP.

    Returns a one-line status message for the terminal.
    """
    key = problem_key(problem_dir)
    now = datetime.now().astimezone()
    previous = _completions(key)
    if previous:
        last = max(previous)
        elapsed = now - last
        if elapsed < MIN_COMPLETION_GAP:
            minutes = int(elapsed.total_seconds() // 60)
            gap = int(MIN_COMPLETION_GAP.total_seconds() // 60)
            return f"Not tracked: last completion was {minutes} min ago (runs within {gap} min count once)"

    _append(
        {
            "id": uuid.uuid4().hex[:12],
            "ts": now.isoformat(timespec="seconds"),
            "type": "complete",
            "problem": key,
            "source": source,
        }
    )
    return f"Tracked: completion #{len(previous) + 1} logged for {problem_dir.name}"
