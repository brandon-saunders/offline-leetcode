// Builds the problem list from the repo's folders and problem-description.md headers.

import { existsSync, readdirSync, readFileSync } from "node:fs";
import { homedir } from "node:os";
import path from "node:path";
import type { Collection, Difficulty, DocKind, ProblemDocs, ProblemMeta, TopicInfo } from "../shared/types.ts";

export const REPO_ROOT = path.resolve(import.meta.dirname, "..", "..");

const DOC_FILES: Record<DocKind, string> = {
  problem: "problem-description.md",
  preface: "preface.md",
  solution: "solution.md",
};

// NeetCode roadmap order; topics not listed here sort alphabetically after these
const LEETCODE_TOPIC_ORDER = [
  "arrays-and-hashing",
  "two-pointers",
  "sliding-window",
  "stack",
  "binary-search",
  "linked-list",
  "trees",
  "tries",
  "heap-and-priority-queue",
  "backtracking",
  "graphs",
  "advanced-graphs",
  "1d-dp",
  "2d-dp",
  "greedy",
  "intervals",
  "math-and-geometry",
  "bit-manipulation",
  "design",
];

const TOPIC_NAMES: Record<string, string> = {
  "1d-dp": "1-D DP",
  "2d-dp": "2-D DP",
  "heap-and-priority-queue": "Heap / Priority Queue",
};

const PROJECT_TOPIC_SLUG = "project-based";

function titleCase(slug: string): string {
  return slug
    .split("-")
    .map((word) => (word === "and" ? "&" : word.charAt(0).toUpperCase() + word.slice(1)))
    .join(" ");
}

function topicName(slug: string): string {
  return TOPIC_NAMES[slug] ?? titleCase(slug);
}

function listDirs(dir: string): string[] {
  if (!existsSync(dir)) return [];
  return readdirSync(dir, { withFileTypes: true })
    .filter((entry) => entry.isDirectory() && !entry.name.startsWith(".") && entry.name !== "__pycache__")
    .map((entry) => entry.name)
    .sort();
}

/** A company's acronym from oa-prep/<company>/company.json ({"acronym": "abc"}), as `run` reads it. */
function readCompanyAcronym(companyDir: string): string | undefined {
  const file = path.join(companyDir, "company.json");
  if (!existsSync(file)) return undefined;
  try {
    const acronym: unknown = JSON.parse(readFileSync(file, "utf8"))?.acronym;
    return typeof acronym === "string" && acronym.trim() ? acronym.trim().toLowerCase() : undefined;
  } catch {
    return undefined;
  }
}

function parseHeader(file: string): { title: string; difficulty: Difficulty } {
  const lines = existsSync(file) ? readFileSync(file, "utf8").split("\n", 12) : [];
  const heading = lines.find((line) => line.startsWith("# ")) ?? "";
  const title = heading.replace(/^#\s+/, "").replace(/^\d+\.\s+/, "").trim();
  let difficulty: Difficulty = "Medium";
  for (const line of lines.slice(1)) {
    const match = line.replace(/^Difficulty:\s*/i, "").match(/^(Easy|Medium|Hard)\b/);
    if (match) {
      difficulty = match[1] as Difficulty;
      break;
    }
  }
  return { title, difficulty };
}

function folderNumber(name: string): number {
  return Number.parseInt(name, 10) || 0;
}

function hasProblemFile(dir: string): boolean {
  return existsSync(path.join(dir, "problem.py"));
}

export function scanRepo(): { problems: ProblemMeta[]; topics: TopicInfo[] } {
  const problems: ProblemMeta[] = [];
  const topics: TopicInfo[] = [];

  const make = (
    folder: string,
    collection: Collection,
    topicSlug: string,
    key: string,
    id: string,
    runCommand: string,
  ): ProblemMeta => {
    const dirName = path.basename(folder);
    const { title, difficulty } = parseHeader(path.join(REPO_ROOT, folder, DOC_FILES.problem));
    return {
      key,
      id,
      num: folderNumber(dirName),
      title: title || titleCase(dirName.replace(/^\d+-/, "")),
      difficulty,
      collection,
      topic: topicName(topicSlug),
      topicSlug,
      folder,
      runCommand,
    };
  };

  const leetcodeDir = path.join(REPO_ROOT, "leetcode");
  const leetcodeTopics = listDirs(leetcodeDir).sort((a, b) => {
    const ia = LEETCODE_TOPIC_ORDER.indexOf(a);
    const ib = LEETCODE_TOPIC_ORDER.indexOf(b);
    return (ia < 0 ? 999 : ia) - (ib < 0 ? 999 : ib) || a.localeCompare(b);
  });
  for (const topic of leetcodeTopics) {
    topics.push({ slug: topic, name: topicName(topic), collection: "leetcode" });
    for (const dir of listDirs(path.join(leetcodeDir, topic))) {
      if (!hasProblemFile(path.join(leetcodeDir, topic, dir))) continue;
      const num = String(folderNumber(dir));
      problems.push(make(`leetcode/${topic}/${dir}`, "leetcode", topic, `leetcode/${dir}`, num, num));
    }
  }

  const oaDir = path.join(REPO_ROOT, "oa-prep");
  for (const company of listDirs(oaDir)) {
    const dirs = listDirs(path.join(oaDir, company)).filter((dir) => hasProblemFile(path.join(oaDir, company, dir)));
    if (dirs.length === 0) continue;
    topics.push({ slug: company, name: topicName(company), collection: "oa" });
    const acronym = readCompanyAcronym(path.join(oaDir, company));
    for (const dir of dirs) {
      const num = folderNumber(dir);
      const folder = `oa-prep/${company}/${dir}`;
      const id = acronym ? `${acronym}-${num}` : `${company}-${num}`;
      const runCommand = acronym ? `${acronym} ${num}` : `${company}/${num}`;
      problems.push(make(folder, "oa", company, folder, id, runCommand));
    }
  }

  const projectDir = path.join(REPO_ROOT, "project-based");
  const projectDirs = listDirs(projectDir).filter((dir) => hasProblemFile(path.join(projectDir, dir)));
  if (projectDirs.length > 0) {
    topics.push({ slug: PROJECT_TOPIC_SLUG, name: "Project-based", collection: "project" });
    for (const dir of projectDirs) {
      const num = folderNumber(dir);
      const folder = `project-based/${dir}`;
      problems.push(make(folder, "project", PROJECT_TOPIC_SLUG, folder, `pb-${num}`, `pb ${num}`));
    }
  }

  return { problems, topics };
}

export function readDocs(folder: string): ProblemDocs {
  // Only serve files from known problem folders
  const known = scanRepo().problems.some((p) => p.folder === folder);
  const read = (kind: DocKind) => {
    if (!known) return null;
    const file = path.join(REPO_ROOT, folder, DOC_FILES[kind]);
    return existsSync(file) ? readFileSync(file, "utf8") : null;
  };
  return { problem: read("problem"), preface: read("preface"), solution: read("solution") };
}

export function displayRepoPath(): string {
  const home = homedir();
  return REPO_ROOT.startsWith(home) ? "~" + REPO_ROOT.slice(home.length) : REPO_ROOT;
}

export { DOC_FILES };
