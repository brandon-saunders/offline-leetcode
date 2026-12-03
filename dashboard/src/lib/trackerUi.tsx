// Tracker filters live above the routes so the problem page can step through the same
// filtered + sorted list, and the breadcrumb returns to the tracker as you left it.

import { createContext, use, useEffect, useMemo, useState, type Dispatch, type ReactNode, type SetStateAction } from "react";
import type { Difficulty, Stage } from "../../shared/types.ts";
import { compareById, DIFFICULTIES, type Problem } from "./model.ts";

export type SortKey = "due" | "last" | "times" | "diff" | "id";
export type View = "list" | "board";

export interface TrackerUi {
  view: View;
  stage: Stage | null;
  diff: Difficulty | "All";
  /** Topic slug, or "" for all topics */
  topic: string;
  sort: SortKey;
  q: string;
  dueOnly: boolean;
  /** Collapsed list groups by stage; Not Started starts collapsed */
  collapsed: Partial<Record<Stage, boolean>>;
}

const DEFAULT_UI: TrackerUi = {
  view: "list",
  stage: null,
  diff: "All",
  topic: "",
  sort: "due",
  q: "",
  dueOnly: false,
  collapsed: { 0: true },
};

const STORAGE_KEY = "dsa-tracker:ui";

function loadUi(): TrackerUi {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) ?? "{}") as Partial<TrackerUi>;
    return { ...DEFAULT_UI, ...saved };
  } catch {
    return DEFAULT_UI;
  }
}

type UiContextValue = [TrackerUi, Dispatch<SetStateAction<TrackerUi>>];
const UiContext = createContext<UiContextValue | null>(null);

export function TrackerUiProvider({ children }: { children: ReactNode }) {
  const [ui, setUi] = useState(loadUi);
  useEffect(() => localStorage.setItem(STORAGE_KEY, JSON.stringify(ui)), [ui]);
  const value = useMemo<UiContextValue>(() => [ui, setUi], [ui]);
  return <UiContext value={value}>{children}</UiContext>;
}

export function useTrackerUi(): UiContextValue {
  const value = use(UiContext);
  if (!value) throw new Error("useTrackerUi must be used inside <TrackerUiProvider>");
  return value;
}

export const FILTERS_CLEARED: Pick<TrackerUi, "stage" | "diff" | "topic" | "q" | "dueOnly"> = {
  stage: null,
  diff: "All",
  topic: "",
  q: "",
  dueOnly: false,
};

export function hasFilters(ui: TrackerUi): boolean {
  return ui.stage !== null || ui.diff !== "All" || ui.topic !== "" || ui.q !== "" || ui.dueOnly;
}

const SORTERS: Record<SortKey, (a: Problem, b: Problem) => number> = {
  due: (a, b) => (a.dueIn ?? 1e9) - (b.dueIn ?? 1e9),
  last: (a, b) => (a.lastAgo ?? 1e9) - (b.lastAgo ?? 1e9),
  times: (a, b) => b.times - a.times,
  diff: (a, b) => DIFFICULTIES[b.difficulty].rank - DIFFICULTIES[a.difficulty].rank,
  id: () => 0,
};

export interface TrackerList {
  /** Every filter except the stage filter (drives the pipeline tiles) */
  base: Problem[];
  /** All filters applied, sorted */
  sorted: Problem[];
}

export function filterAndSort(problems: Problem[], ui: TrackerUi): TrackerList {
  const q = ui.q.trim().toLowerCase().replace(/^#/, "");
  const base = problems.filter(
    (p) =>
      (ui.diff === "All" || p.difficulty === ui.diff) &&
      (ui.topic === "" || p.topicSlug === ui.topic) &&
      (!q || p.title.toLowerCase().includes(q) || p.id.toLowerCase() === q) &&
      (!ui.dueOnly || p.due),
  );
  const sorted = base
    .filter((p) => ui.stage === null || p.stage === ui.stage)
    .sort((a, b) => SORTERS[ui.sort](a, b) || compareById(a, b));
  return { base, sorted };
}
