// Types shared by the API (server/) and the UI (src/)

export type Stage = 0 | 1 | 2 | 3 | 4; // Not Started, Learning, In Review, Last Check, Down Cold
export type Difficulty = "Easy" | "Medium" | "Hard";
export type Collection = "leetcode" | "oa" | "project";
export type DocKind = "problem" | "preface" | "solution";

export interface ProblemMeta {
  /** Stable progress key, e.g. "leetcode/0042-trapping-rain-water" */
  key: string;
  /** Short label shown after "#", e.g. "42", "pan-1", "pb-1" */
  id: string;
  /** Number from the folder name, used for sorting */
  num: number;
  title: string;
  difficulty: Difficulty;
  collection: Collection;
  topic: string;
  topicSlug: string;
  /** Repo-relative folder, e.g. "leetcode/two-pointers/0042-trapping-rain-water" */
  folder: string;
  /** `run` selector for this problem, e.g. "42", "abc 1", "pb 1" */
  runCommand: string;
}

export interface Completion {
  id: string;
  ts: string;
  /** Stage the problem was in right after this completion */
  stage: Stage;
  source: "run" | "manual";
}

export interface ProblemProgress {
  stage: Stage;
  completions: Completion[];
}

export interface TopicInfo {
  slug: string;
  name: string;
  collection: Collection;
}

export interface AppState {
  repoPath: string;
  problems: ProblemMeta[];
  topics: TopicInfo[];
  progress: Record<string, ProblemProgress>;
}

export interface ProblemDocs {
  problem: string | null;
  preface: string | null;
  solution: string | null;
}

export type Action =
  | { type: "complete"; problem: string }
  | { type: "stage"; problem: string; stage: Stage }
  /** Undo a completion; the log keeps it, replay skips it */
  | { type: "remove"; problem: string; completion: string };

export interface ActionResult {
  state: AppState;
  /** Id of the appended event (the new completion's id for a complete action) */
  eventId: string;
}
