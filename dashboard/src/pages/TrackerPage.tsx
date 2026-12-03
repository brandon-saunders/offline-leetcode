import { useEffect, useRef, useState } from "react";
import { useLocation, useNavigate } from "react-router";
import type { Difficulty, Stage } from "../../shared/types.ts";
import { ArrowRight, BoardIcon, Chevron, ListIcon, ReviewIcon, SearchIcon } from "../components/icons.tsx";
import { StageIcon } from "../components/StageIcon.tsx";
import { useData } from "../lib/data.tsx";
import { DIFFICULTIES, DUE_COLOR, dueInfo, nextStage, problemPath, relativeDays, STAGE_VALUES, STAGES, type Problem } from "../lib/model.ts";
import { FILTERS_CLEARED, filterAndSort, hasFilters, useTrackerUi, type SortKey } from "../lib/trackerUi.tsx";

// Actionable stages first; Not Started last (and collapsed by default)
const GROUP_ORDER: Stage[] = [1, 2, 3, 4, 0];
const GROUP_PAGE = 8;
const COLUMN_PAGE = (stage: Stage) => (stage === 0 ? 10 : 14);
const MORE_STEP = 20;

/** Navigation state that focuses (and selects) the search field on arrival, used by the global 'f' hotkey */
export const FOCUS_SEARCH = { focusSearch: true } as const;

const DIFF_OPTIONS: (Difficulty | "All")[] = ["All", "Easy", "Medium", "Hard"];
const SORT_OPTIONS: { value: SortKey; label: string }[] = [
  { value: "due", label: "Review due" },
  { value: "last", label: "Last completed" },
  { value: "times", label: "Times completed" },
  { value: "diff", label: "Difficulty" },
  { value: "id", label: "Problem #" },
];

export function TrackerPage() {
  const { state, problems, act } = useData();
  const [ui, setUi] = useTrackerUi();
  const navigate = useNavigate();
  const [limits, setLimits] = useState<Record<string, number>>({});
  const location = useLocation();
  const searchRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if ((location.state as Partial<typeof FOCUS_SEARCH> | null)?.focusSearch !== true) return;
    searchRef.current?.focus();
    searchRef.current?.select();
    // Consume the request so reloads and back/forward don't refocus the field
    navigate(location.pathname, { replace: true, state: null });
  }, [location, navigate]);

  const { base, sorted } = filterAndSort(problems, ui);
  const dueTotal = problems.filter((p) => p.due).length;
  const open = (p: Problem) => navigate(problemPath(p.key));
  const bump = (key: string, initial: number) => setLimits((prev) => ({ ...prev, [key]: (prev[key] ?? initial) + MORE_STEP }));
  const isList = ui.view === "list";

  return (
    <div className="page tight">
      <header className="page-head">
        <div>
          <div className="eyebrow">Lifecycle</div>
          <h1 className="page-title">Tracker</h1>
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 10, alignItems: "center" }}>
          <div role="group" aria-label="View" className="seg-group">
            <button type="button" className={isList ? "seg on" : "seg"} aria-pressed={isList} onClick={() => setUi((u) => ({ ...u, view: "list" }))}>
              <ListIcon size={14} />
              List
            </button>
            <button type="button" className={!isList ? "seg on" : "seg"} aria-pressed={!isList} onClick={() => setUi((u) => ({ ...u, view: "board" }))}>
              <BoardIcon />
              Board
            </button>
          </div>
          <button type="button" className="btn primary" onClick={() => setUi((u) => ({ ...u, dueOnly: true, stage: null, sort: "due" }))}>
            <ReviewIcon />
            Review queue · {dueTotal}
          </button>
        </div>
      </header>

      <section aria-label="Lifecycle stages" className="pipeline">
        {STAGE_VALUES.map((stage) => {
          const items = base.filter((p) => p.stage === stage);
          const due = items.filter((p) => p.due).length;
          const on = ui.stage === stage;
          return (
            <button
              key={stage}
              type="button"
              className={on ? "tile on" : "tile"}
              aria-pressed={on}
              onClick={() => setUi((u) => ({ ...u, stage: on ? null : stage }))}
            >
              <div className="tile-top">
                <span className="tile-name">
                  <StageIcon stage={stage} />
                  {STAGES[stage].name}
                </span>
                <span className="mono muted" style={{ fontSize: 11 }}>
                  0{stage + 1}
                </span>
              </div>
              <div className="tile-mid">
                <span className="tile-count">{items.length}</span>
                <span style={{ fontSize: 12, color: due ? DUE_COLOR : "var(--ink-subtle)" }}>
                  {stage === 0 ? "to start" : due ? `${due} due` : "all caught up"}
                </span>
              </div>
              <div className="track">
                <div className="fill" style={{ width: `${base.length ? (items.length / base.length) * 100 : 0}%`, background: STAGES[stage].color }} />
              </div>
            </button>
          );
        })}
      </section>

      <section aria-label="Filters" className="filters">
        <label className="search">
          <span className="sr">Search problems</span>
          <SearchIcon />
          <input ref={searchRef} className="field" type="search" placeholder="Search by title or #" value={ui.q} onChange={(e) => setUi((u) => ({ ...u, q: e.target.value }))} />
        </label>
        <div role="group" aria-label="Difficulty" className="seg-group">
          {DIFF_OPTIONS.map((d) => (
            <button key={d} type="button" className={ui.diff === d ? "seg on" : "seg"} aria-pressed={ui.diff === d} onClick={() => setUi((u) => ({ ...u, diff: d }))}>
              {d !== "All" && <span className="dot" style={{ background: DIFFICULTIES[d].color }} />}
              {d}
            </button>
          ))}
        </div>
        <label className="labeled">
          Topic
          <select className="field" value={ui.topic} onChange={(e) => setUi((u) => ({ ...u, topic: e.target.value }))}>
            <option value="">All topics</option>
            {state.topics.map((t) => (
              <option key={t.slug} value={t.slug}>
                {t.collection === "oa" ? `OA · ${t.name}` : t.name}
              </option>
            ))}
          </select>
        </label>
        <label className="labeled">
          Sort
          <select className="field" value={ui.sort} onChange={(e) => setUi((u) => ({ ...u, sort: e.target.value as SortKey }))}>
            {SORT_OPTIONS.map((o) => (
              <option key={o.value} value={o.value}>
                {o.label}
              </option>
            ))}
          </select>
        </label>
        <button type="button" className={ui.dueOnly ? "btn on" : "btn"} aria-pressed={ui.dueOnly} onClick={() => setUi((u) => ({ ...u, dueOnly: !u.dueOnly }))}>
          <span className="dot" style={{ background: DUE_COLOR }} />
          Due only
        </button>
        {/* Always rendered so the filter bar (and search width) stays put; disabled when there is nothing to clear */}
        <button type="button" className="btn ghost" disabled={!hasFilters(ui)} onClick={() => setUi((u) => ({ ...u, ...FILTERS_CLEARED }))}>
          Clear filters
        </button>
      </section>

      {isList ? (
        <div className="list">
          <div className="scroll" style={{ overflowX: "auto" }}>
            <div className="list-inner">
              <div className="cols list-head">
                <span />
                <span>#</span>
                <span>Problem</span>
                <span>Topic</span>
                <span>Difficulty</span>
                <span className="right">Done</span>
                <span className="right">Last</span>
                <span className="right">Next review</span>
                <span />
              </div>
              {GROUP_ORDER.filter((stage) => ui.stage === null || ui.stage === stage).map((stage) => {
                const items = sorted.filter((p) => p.stage === stage);
                const limit = limits[`g${stage}`] ?? GROUP_PAGE;
                const expanded = !ui.collapsed[stage];
                const due = items.filter((p) => p.due).length;
                return (
                  <div key={stage}>
                    <button
                      type="button"
                      className="grouphead"
                      aria-expanded={expanded}
                      onClick={() => setUi((u) => ({ ...u, collapsed: { ...u.collapsed, [stage]: expanded } }))}
                    >
                      <svg className="chev" width="10" height="10" viewBox="0 0 10 10" aria-hidden="true" style={{ transform: `rotate(${expanded ? 90 : 0}deg)` }}>
                        <path d="M3.5 2l3 3-3 3" stroke="#8a8f98" strokeWidth="1.5" fill="none" strokeLinecap="round" strokeLinejoin="round" />
                      </svg>
                      <StageIcon stage={stage} />
                      <span>{STAGES[stage].name}</span>
                      <span className="mono muted" style={{ fontSize: 12 }}>
                        {items.length}
                      </span>
                      {due > 0 && <span className="due-pill">{due} due</span>}
                    </button>
                    {expanded && (
                      <>
                        {items.slice(0, limit).map((p) => (
                          <ListRow key={p.key} p={p} onOpen={() => open(p)} />
                        ))}
                        {items.length > limit && (
                          <button type="button" className="more" onClick={() => bump(`g${stage}`, GROUP_PAGE)}>
                            Show {Math.min(MORE_STEP, items.length - limit)} more
                          </button>
                        )}
                        {items.length === 0 && <div className="group-empty">Nothing here with these filters</div>}
                      </>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      ) : (
        <div className="board scroll">
          <div className="board-cols">
            {STAGE_VALUES.map((stage) => {
              const items = sorted.filter((p) => p.stage === stage);
              const initial = COLUMN_PAGE(stage);
              const limit = limits[`c${stage}`] ?? initial;
              const due = items.filter((p) => p.due).length;
              return (
                <div className="kcol" key={stage}>
                  <div className="kcol-head">
                    <span className="tile-name">
                      <StageIcon stage={stage} />
                      {STAGES[stage].name}
                      <span className="mono muted" style={{ fontSize: 12, fontWeight: 400 }}>
                        {items.length}
                      </span>
                    </span>
                    {due > 0 && <span style={{ fontSize: 11, color: DUE_COLOR }}>{due} due</span>}
                  </div>
                  <div className="kcol-body scroll">
                    {items.slice(0, limit).map((p) => (
                      <BoardCard key={p.key} p={p} onOpen={() => open(p)} onAdvance={(to) => act({ type: "stage", problem: p.key, stage: to })} />
                    ))}
                    {items.length > limit && (
                      <button type="button" className="more board-more" onClick={() => bump(`c${stage}`, initial)}>
                        Show {Math.min(MORE_STEP, items.length - limit)} more
                      </button>
                    )}
                    {items.length === 0 && <div className="board-empty">Empty</div>}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}

function ListRow({ p, onOpen }: { p: Problem; onOpen: () => void }) {
  const due = dueInfo(p);
  return (
    <button type="button" className="row cols" onClick={onOpen} aria-label={`Open ${p.title}`}>
      <StageIcon stage={p.stage} label />
      <span className="mono muted ellipsis" style={{ fontSize: 12 }}>
        {p.id}
      </span>
      <span className="ellipsis">{p.title}</span>
      <span className="ellipsis" style={{ fontSize: 12 }}>
        <span className="chip">{p.topic}</span>
      </span>
      <span style={{ display: "flex", alignItems: "center", gap: 6, fontSize: 12, color: "var(--ink-muted)" }}>
        <span className="dot" style={{ background: DIFFICULTIES[p.difficulty].color }} />
        {p.difficulty}
      </span>
      <span className="mono right" style={{ fontSize: 12, color: p.times ? "var(--ink-muted)" : "var(--ink-subtle)" }}>
        {p.times ? `×${p.times}` : "—"}
      </span>
      <span className="right muted" style={{ fontSize: 12 }}>
        {relativeDays(p.lastAgo)}
      </span>
      <span className="right" style={{ fontSize: 12, color: due.color, fontWeight: due.weight }}>
        {due.label}
      </span>
      <span className="go" aria-hidden="true" style={{ color: "var(--ink-subtle)", display: "flex" }}>
        <Chevron />
      </span>
    </button>
  );
}

function BoardCard({ p, onOpen, onAdvance }: { p: Problem; onOpen: () => void; onAdvance: (to: Stage) => void }) {
  const due = dueInfo(p);
  const next = nextStage(p.stage);
  return (
    <div className="kwrap">
      <button type="button" className="kcard" onClick={onOpen} aria-label={`Open ${p.title}`}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", width: "100%" }}>
          <span className="mono muted" style={{ fontSize: 11 }}>
            #{p.id}
          </span>
          <span style={{ fontSize: 11, color: due.color, fontWeight: due.weight }}>{due.label}</span>
        </div>
        <div className="kcard-title">{p.title}</div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 6, alignItems: "center" }}>
          <span className="chip">
            <span className="dot" style={{ background: DIFFICULTIES[p.difficulty].color }} />
            {p.difficulty}
          </span>
          <span className="chip">{p.topic}</span>
        </div>
        <div className="kcard-foot">
          <span className="mono">{p.times ? `×${p.times}` : "—"}</span>
          <span>{relativeDays(p.lastAgo)}</span>
        </div>
      </button>
      {next !== null && (
        <button type="button" className="btn adv" aria-label={`Advance ${p.title} to ${STAGES[next].name}`} title={`Advance to ${STAGES[next].name}`} onClick={() => onAdvance(next)}>
          {STAGES[next].name}
          <ArrowRight />
        </button>
      )}
    </div>
  );
}
