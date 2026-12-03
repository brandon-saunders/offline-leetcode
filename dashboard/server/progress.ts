// Reads and appends the progress event log (.tracker/events.jsonl), shared with scripts/progress.py.

import { randomUUID } from "node:crypto";
import { appendFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import path from "node:path";
import type { Action, ProblemProgress, Stage } from "../shared/types.ts";
import { REPO_ROOT } from "./repo.ts";

// TRACKER_DIR lets you point the dashboard at a scratch log (e.g. sample data) without touching yours
export const TRACKER_DIR = process.env.TRACKER_DIR ? path.resolve(process.env.TRACKER_DIR) : path.join(REPO_ROOT, ".tracker");
export const EVENTS_FILE = path.join(TRACKER_DIR, "events.jsonl");

type Event =
  | { id: string; ts: string; type: "complete"; problem: string; source?: "run" | "manual" }
  | { id: string; ts: string; type: "stage"; problem: string; stage: Stage }
  | { id: string; ts: string; type: "remove"; problem: string; target: string };

function readEvents(): Event[] {
  if (!existsSync(EVENTS_FILE)) return [];
  const events: Event[] = [];
  for (const line of readFileSync(EVENTS_FILE, "utf8").split("\n")) {
    if (!line.trim()) continue;
    try {
      events.push(JSON.parse(line) as Event);
    } catch {
      // skip a torn or hand-edited line rather than losing the whole log
    }
  }
  return events;
}

/** Replays the log into the current stage and completion history per problem. */
export function readProgress(): Record<string, ProblemProgress> {
  const progress: Record<string, ProblemProgress> = {};
  const events = readEvents().sort((a, b) => Date.parse(a.ts) - Date.parse(b.ts));
  // Removed completions are skipped entirely, so the stage advance they caused reverts too
  const removed = new Set(events.flatMap((e) => (e.type === "remove" ? [e.target] : [])));
  for (const event of events) {
    if (event.type === "remove" || removed.has(event.id)) continue;
    const entry = (progress[event.problem] ??= { stage: 0, completions: [] });
    if (event.type === "complete") {
      // Each completion advances the problem one stage; Down Cold stays put
      if (entry.stage < 4) entry.stage = (entry.stage + 1) as Stage;
      entry.completions.push({ id: event.id, ts: event.ts, stage: entry.stage, source: event.source ?? "run" });
    } else if (event.type === "stage" && Number.isInteger(event.stage) && event.stage >= 0 && event.stage <= 4) {
      entry.stage = event.stage;
    }
  }
  return progress;
}

/** Local time with its UTC offset, matching Python's datetime.now().astimezone().isoformat() */
function localIsoTimestamp(date = new Date()): string {
  const pad = (n: number) => String(Math.trunc(Math.abs(n))).padStart(2, "0");
  const offset = -date.getTimezoneOffset();
  const sign = offset >= 0 ? "+" : "-";
  return (
    `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}` +
    `T${pad(date.getHours())}:${pad(date.getMinutes())}:${pad(date.getSeconds())}` +
    `${sign}${pad(offset / 60)}:${pad(offset % 60)}`
  );
}

/** Appends the event for an action and returns its id */
export function appendAction(action: Action): string {
  const base = { id: randomUUID().replaceAll("-", "").slice(0, 12), ts: localIsoTimestamp(), problem: action.problem };
  let event: Event;
  switch (action.type) {
    case "complete":
      event = { ...base, type: "complete", source: "manual" };
      break;
    case "stage":
      event = { ...base, type: "stage", stage: action.stage };
      break;
    case "remove":
      event = { ...base, type: "remove", target: action.completion };
      break;
  }
  mkdirSync(TRACKER_DIR, { recursive: true });
  appendFileSync(EVENTS_FILE, JSON.stringify(event) + "\n", "utf8");
  return event.id;
}
