import { useEffect, useState } from "react";
import { Link, useNavigate, useSearchParams } from "react-router";
import type { Completion, DocKind, ProblemDocs, Stage } from "../../shared/types.ts";
import { ArrowRight, CheckIcon, Chevron, FileIcon } from "../components/icons.tsx";
import { Markdown } from "../components/Markdown.tsx";
import { useToast } from "../components/Toast.tsx";
import { StageIcon } from "../components/StageIcon.tsx";
import { useData } from "../lib/data.tsx";
import { compareById, dayNumber, DIFFICULTIES, dueInfo, nextStage, problemPath, shortDate, STAGE_VALUES, STAGES } from "../lib/model.ts";
import { FILTERS_CLEARED, filterAndSort, useTrackerUi } from "../lib/trackerUi.tsx";

const TABS: { kind: DocKind; label: string; file: string; desc: string }[] = [
  { kind: "problem", label: "Problem", file: "problem-description.md", desc: "Problem description" },
  { kind: "preface", label: "Preface", file: "preface.md", desc: "Approach and patterns" },
  { kind: "solution", label: "Solution", file: "solution.md", desc: "Code and complexity" },
];

const HISTORY_LIMIT = 5;

export function ProblemPage({ problemKey }: { problemKey: string }) {
  const { problems, byKey, today, act } = useData();
  const [ui, setUi] = useTrackerUi();
  const navigate = useNavigate();
  const [params, setParams] = useSearchParams();
  const [docs, setDocs] = useState<ProblemDocs | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [historyOpen, setHistoryOpen] = useState(false);
  const showToast = useToast();

  const problem = byKey.get(problemKey);
  const folder = problem?.folder;

  useEffect(() => {
    if (!folder) return;
    let live = true;
    fetch(`/api/docs?folder=${encodeURIComponent(folder)}`)
      .then((res) => res.json() as Promise<ProblemDocs>)
      .then((next) => live && setDocs(next))
      .catch(() => live && setDocs({ problem: null, preface: null, solution: null }));
    return () => {
      live = false;
    };
  }, [folder]);

  if (!problem) {
    return (
      <div className="page">
        <h1 className="page-title">Problem not found</h1>
        <p className="muted">
          No problem folder matches <span className="mono">{problemKey}</span>. <Link to="/tracker">Back to the tracker</Link>
        </p>
      </div>
    );
  }

  const tabParam = params.get("tab");
  const tab: DocKind = tabParam === "preface" || tabParam === "solution" ? tabParam : "problem";
  const setTab = (kind: DocKind) => setParams(kind === "problem" ? {} : { tab: kind }, { replace: true });

  // Step through the tracker's current filtered + sorted list; fall back to every problem
  const { sorted } = filterAndSort(problems, ui);
  const seq = sorted.some((p) => p.key === problem.key) ? sorted : [...problems].sort(compareById);
  const idx = seq.findIndex((p) => p.key === problem.key);
  const prev = idx > 0 ? seq[idx - 1] : null;
  const next = idx < seq.length - 1 ? seq[idx + 1] : null;

  const due = dueInfo(problem);
  const following = nextStage(problem.stage);
  const doc = docs?.[tab] ?? null;
  const activeTab = TABS.find((t) => t.kind === tab)!;
  const words = doc ? doc.split(/\s+/).filter(Boolean).length : 0;
  const history = [...problem.completions].reverse();

  const run = async (action: Parameters<typeof act>[0]) => {
    try {
      setActionError(null);
      await act(action);
    } catch (err) {
      setActionError(err instanceof Error ? err.message : String(err));
    }
  };
  const setStage = (stage: Stage) => run({ type: "stage", problem: problem.key, stage });

  const logCompletion = async () => {
    try {
      setActionError(null);
      const completion = await act({ type: "complete", problem: problem.key });
      showToast({
        message: "Completion logged",
        detail: `#${problem.id} ${problem.title}`,
        onUndo: () => act({ type: "remove", problem: problem.key, completion }),
      });
    } catch (err) {
      setActionError(err instanceof Error ? err.message : String(err));
    }
  };
  const removeCompletion = (c: Completion) => run({ type: "remove", problem: problem.key, completion: c.id });

  const filterTopic = () => {
    setUi((prevUi) => ({ ...prevUi, ...FILTERS_CLEARED, topic: problem.topicSlug }));
    navigate("/tracker");
  };

  const lastShort = problem.lastAgo === null ? "—" : problem.lastAgo === 0 ? "Today" : `${problem.lastAgo}d`;

  return (
    <div className="page">
      <div className="page-head" style={{ alignItems: "center" }}>
        <nav aria-label="Breadcrumb" className="crumbs">
          <Link className="crumb" to="/tracker">
            <Chevron dir="left" />
            Tracker
          </Link>
          <span className="crumb-sep" aria-hidden="true">
            /
          </span>
          <button type="button" className="crumb" onClick={filterTopic}>
            {problem.topic}
          </button>
          <span className="crumb-sep" aria-hidden="true">
            /
          </span>
          <span className="mono" aria-current="page" style={{ fontSize: 12, color: "var(--ink-muted)", padding: "4px 6px" }}>
            #{problem.id}
          </span>
        </nav>
        <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
          <span className="muted" style={{ fontSize: 12 }}>
            {idx + 1} of {seq.length}
          </span>
          <button type="button" className="btn icon" aria-label="Previous problem" disabled={!prev} onClick={() => prev && navigate(problemPath(prev.key))}>
            <Chevron dir="left" />
          </button>
          <button type="button" className="btn icon" aria-label="Next problem" disabled={!next} onClick={() => next && navigate(problemPath(next.key))}>
            <Chevron />
          </button>
        </div>
      </div>

      <header style={{ display: "flex", flexDirection: "column", gap: 14 }}>
        <h1 className="problem-title">{problem.title}</h1>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "center" }}>
          <span className="pill" style={{ color: "var(--ink)" }}>
            <StageIcon stage={problem.stage} />
            {STAGES[problem.stage].name}
          </span>
          <span className="pill" style={{ gap: 6 }}>
            <span className="dot" style={{ background: DIFFICULTIES[problem.difficulty].color }} />
            {problem.difficulty}
          </span>
          <span className="pill" style={{ color: due.color, background: due.overdue ? "var(--due-bg)" : undefined }}>
            {due.long}
          </span>
          <span className="pill">{problem.topic}</span>
        </div>
      </header>

      <div className="problem-body">
        <section className="card viewer" aria-label="Problem files">
          <div className="viewer-bar">
            <div role="tablist" aria-label="File" className="seg-group">
              {TABS.map((t) => (
                <button
                  key={t.kind}
                  type="button"
                  role="tab"
                  id={`tab-${t.kind}`}
                  aria-selected={t.kind === tab}
                  aria-controls="doc-panel"
                  className={t.kind === tab ? "seg on" : "seg"}
                  onClick={() => setTab(t.kind)}
                >
                  <FileIcon kind={t.kind} />
                  {t.label}
                </button>
              ))}
            </div>
            <div className="viewer-meta">
              <span className="mono ellipsis" style={{ color: "var(--ink-muted)" }}>
                {activeTab.file}
              </span>
              {doc && (
                <>
                  <span aria-hidden="true">·</span>
                  <span style={{ whiteSpace: "nowrap" }}>{Math.max(1, Math.round(words / 200))} min read</span>
                </>
              )}
            </div>
          </div>
          <article key={tab} id="doc-panel" role="tabpanel" aria-labelledby={`tab-${tab}`} className="doc">
            {docs === null ? (
              <p className="doc-missing">Loading...</p>
            ) : doc === null ? (
              <p className="doc-missing">
                No <span className="mono">{activeTab.file}</span> in this folder.
              </p>
            ) : (
              <Markdown source={doc} />
            )}
          </article>
        </section>

        <aside aria-label="Progress" className="rail">
          <div className="card lift rail-card">
            <div className="rail-label">STAGE</div>
            <div className="steps">
              {STAGE_VALUES.map((stage) => (
                <button
                  key={stage}
                  type="button"
                  className={stage === problem.stage ? "step on" : stage < problem.stage ? "step past" : "step"}
                  aria-pressed={stage === problem.stage}
                  title={STAGES[stage].name}
                  onClick={() => setStage(stage)}
                >
                  <StageIcon stage={stage} />
                  <span style={{ whiteSpace: "nowrap" }}>{STAGES[stage].short}</span>
                </button>
              ))}
            </div>
            <div className="actions">
              <button type="button" className="btn primary" onClick={logCompletion}>
                <CheckIcon />
                Log completion
              </button>
              {following !== null && (
                <button type="button" className="btn" onClick={() => setStage(following)}>
                  Move to {STAGES[following].name}
                  <ArrowRight size={12} />
                </button>
              )}
            </div>
            {actionError && (
              <div role="alert" style={{ fontSize: 12, color: "#eb5757" }}>
                {actionError}
              </div>
            )}
          </div>

          <div className="stat-tiles">
            <div className="card lift stat-tile">
              <span className="k">Completed</span>
              <span className="v">{problem.times}×</span>
            </div>
            <div className="card lift stat-tile">
              <span className="k">Last</span>
              <span className="v">{lastShort}</span>
            </div>
            <div className="card lift stat-tile">
              <span className="k">Next review</span>
              <span className="v" style={{ color: due.overdue ? due.color : undefined }}>
                {due.short}
              </span>
            </div>
          </div>

          <div className="card lift rail-card" style={{ gap: 10 }}>
            <div className="rail-label">FILES</div>
            <div className="mono ellipsis" style={{ fontSize: 11, color: "var(--ink-subtle)" }} title={problem.folder}>
              {problem.folder}/
            </div>
            <div style={{ display: "flex", flexDirection: "column", gap: 2 }}>
              {TABS.map((t) => (
                <button
                  key={t.kind}
                  type="button"
                  className={t.kind === tab ? "frow on" : "frow"}
                  disabled={docs !== null && docs[t.kind] === null}
                  onClick={() => setTab(t.kind)}
                >
                  <FileIcon kind={t.kind} />
                  <span style={{ display: "flex", flexDirection: "column", gap: 2, minWidth: 0 }}>
                    <span className="mono" style={{ fontSize: 12 }}>
                      {t.file}
                    </span>
                    <span style={{ fontSize: 11, color: "var(--ink-subtle)" }}>{t.desc}</span>
                  </span>
                </button>
              ))}
            </div>
            <div className="run-hint">
              Run <code>run {problem.runCommand}</code> in the terminal. A full passing run logs a completion here.
            </div>
          </div>

          <div className="card lift rail-card" style={{ gap: 10 }}>
            <div className="rail-label">HISTORY</div>
            {history.length === 0 ? (
              <div className="muted" style={{ fontSize: 12 }}>
                Not attempted yet.
              </div>
            ) : (
              <div style={{ display: "flex", flexDirection: "column" }}>
                {(historyOpen ? history : history.slice(0, HISTORY_LIMIT)).map((c) => (
                  <HistoryRow key={c.id} completion={c} today={today} onRemove={() => removeCompletion(c)} />
                ))}
                {history.length > HISTORY_LIMIT && (
                  <button type="button" className="history-row history-more" aria-expanded={historyOpen} onClick={() => setHistoryOpen((open) => !open)}>
                    <span className="dot" style={{ background: "var(--hairline-strong)" }} />
                    <span>{historyOpen ? "Show less" : `+${history.length - HISTORY_LIMIT} earlier`}</span>
                  </button>
                )}
              </div>
            )}
          </div>
        </aside>
      </div>
    </div>
  );
}

function HistoryRow({ completion: c, today, onRemove }: { completion: Completion; today: number; onRemove: () => void }) {
  const [confirming, setConfirming] = useState(false);
  const day = dayNumber(new Date(c.ts));
  const time = new Date(c.ts).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });
  const when = day === today ? time : shortDate(day);

  if (confirming) {
    return (
      <div className="history-row confirming">
        <span className="dot" style={{ background: STAGES[c.stage].color }} />
        <span style={{ color: "var(--ink)" }}>Remove {when} completion?</span>
        <span className="history-confirm">
          <button type="button" className="btn danger" onClick={onRemove}>
            Remove
          </button>
          <button type="button" className="btn ghost" autoFocus onClick={() => setConfirming(false)}>
            Cancel
          </button>
        </span>
      </div>
    );
  }

  return (
    <div className="history-row">
      <span className="dot" style={{ background: STAGES[c.stage].color }} />
      <span style={{ color: "var(--ink-muted)" }}>
        Completed · {STAGES[c.stage].name}
        {c.source === "manual" && <span className="muted"> · manual</span>}
      </span>
      <span className="muted" title={`${shortDate(day)}, ${time}`}>
        {when}
      </span>
      <button type="button" className="history-remove" aria-label={`Remove the ${shortDate(day)}, ${time} completion`} title="Remove completion" onClick={() => setConfirming(true)}>
        <svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true">
          <path d="M2.5 2.5l5 5M7.5 2.5l-5 5" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" />
        </svg>
      </button>
    </div>
  );
}
