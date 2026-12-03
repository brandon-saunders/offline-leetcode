import type { AppState, Completion, Difficulty, ProblemMeta, Stage } from "../../shared/types.ts";

export interface StageInfo {
  name: string;
  short: string;
  color: string;
  /** Color used in stacked bars and charts */
  bar: string;
  /** Fraction of the inner pie in the status icon */
  frac: number;
  /** Review interval in days; null for Not Started */
  interval: number | null;
}

export const STAGES: readonly StageInfo[] = [
  { name: "Not Started", short: "New", color: "#8a8f98", bar: "#2a2c33", frac: 0, interval: null },
  { name: "Learning", short: "Learn", color: "#f2994a", bar: "#f2994a", frac: 0.25, interval: 1 },
  { name: "In Review", short: "Review", color: "#f2c94c", bar: "#f2c94c", frac: 0.5, interval: 3 },
  { name: "Last Check", short: "Check", color: "#828fff", bar: "#5e6ad2", frac: 0.75, interval: 7 },
  { name: "Down Cold", short: "Cold", color: "#4cb782", bar: "#4cb782", frac: 1, interval: 30 },
];

export const STAGE_VALUES: readonly Stage[] = [0, 1, 2, 3, 4];

export const DIFFICULTIES: Record<Difficulty, { color: string; rank: number }> = {
  Easy: { color: "#26b5ce", rank: 1 },
  Medium: { color: "#f2c94c", rank: 2 },
  Hard: { color: "#eb5757", rank: 3 },
};

export const DUE_COLOR = "#f2994a";

export interface Problem extends ProblemMeta {
  stage: Stage;
  completions: Completion[];
  times: number;
  /** Local calendar day number of the last completion */
  lastDay: number | null;
  /** Days since the last completion */
  lastAgo: number | null;
  /** Days until the next review (negative when overdue); null when there is no schedule */
  dueIn: number | null;
  due: boolean;
}

// ---------- dates ----------

export const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
export const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

/** Calendar day index in local time, so day math ignores DST and time of day */
export function dayNumber(date: Date): number {
  return Math.floor(Date.UTC(date.getFullYear(), date.getMonth(), date.getDate()) / 86_400_000);
}

export function dateFromDay(day: number): Date {
  const utc = new Date(day * 86_400_000);
  return new Date(utc.getUTCFullYear(), utc.getUTCMonth(), utc.getUTCDate());
}

export function shortDate(day: number): string {
  const d = dateFromDay(day);
  return `${MONTHS[d.getMonth()]} ${d.getDate()}`;
}

export function longDate(day: number): string {
  const d = dateFromDay(day);
  return `${WEEKDAYS[d.getDay()]}, ${MONTHS[d.getMonth()]} ${d.getDate()}`;
}

export function relativeDays(ago: number | null): string {
  if (ago === null) return "—";
  if (ago === 0) return "Today";
  if (ago === 1) return "Yesterday";
  if (ago < 30) return `${ago}d ago`;
  return `${Math.round(ago / 7)}w ago`;
}

// ---------- problems ----------

export function buildProblems(state: AppState, today: number): Problem[] {
  return state.problems.map((meta) => {
    const progress = state.progress[meta.key];
    const stage = progress?.stage ?? 0;
    const completions = progress?.completions ?? [];
    const lastDay = completions.length
      ? Math.max(...completions.map((c) => dayNumber(new Date(c.ts))))
      : null;
    const lastAgo = lastDay === null ? null : today - lastDay;
    const interval = STAGES[stage].interval;
    const dueIn = interval === null || lastAgo === null ? null : interval - lastAgo;
    return {
      ...meta,
      stage,
      completions,
      times: completions.length,
      lastDay,
      lastAgo,
      dueIn,
      due: dueIn !== null && dueIn <= 0,
    };
  });
}

export interface DueInfo {
  label: string;
  long: string;
  short: string;
  color: string;
  weight: number;
  overdue: boolean;
}

export function dueInfo(p: Problem): DueInfo {
  const plain = { color: "#8a8f98", weight: 400, overdue: false };
  if (p.dueIn === null) {
    if (p.stage === 0) return { ...plain, label: "—", long: "Not started", short: "—" };
    return { ...plain, label: "—", long: "No completions yet", short: "—" };
  }
  if (p.dueIn < 0) {
    const late = -p.dueIn;
    return { label: `Overdue ${late}d`, long: `Review overdue by ${late}d`, short: `${late}d late`, color: DUE_COLOR, weight: 500, overdue: true };
  }
  if (p.dueIn === 0) {
    return { label: "Due today", long: "Review due today", short: "Today", color: DUE_COLOR, weight: 500, overdue: true };
  }
  return { label: `in ${p.dueIn}d`, long: `Next review in ${p.dueIn}d`, short: `${p.dueIn}d`, color: "#d0d6e0", weight: 400, overdue: false };
}

export function nextStage(stage: Stage): Stage | null {
  return stage < 4 ? ((stage + 1) as Stage) : null;
}

/** Collection order, then folder number: LeetCode, OA prep, project-based */
export function compareById(a: Problem, b: Problem): number {
  const order = { leetcode: 0, oa: 1, project: 2 };
  if (a.collection !== b.collection) return order[a.collection] - order[b.collection];
  // LeetCode numbers are unique across topics; OA numbers restart per company
  if (a.collection === "oa" && a.topicSlug !== b.topicSlug) return a.topicSlug.localeCompare(b.topicSlug);
  return a.num - b.num;
}

export function problemPath(key: string): string {
  return `/tracker/${key}`;
}
