import { useMemo, useState, type ReactNode } from "react";
import { useNavigate } from "react-router";
import type { Difficulty, Stage } from "../../shared/types.ts";
import { StageIcon } from "../components/StageIcon.tsx";
import { useData } from "../lib/data.tsx";
import {
  dateFromDay,
  dayNumber,
  DIFFICULTIES,
  longDate,
  MONTHS,
  problemPath,
  relativeDays,
  shortDate,
  STAGE_VALUES,
  STAGES,
  type Problem,
} from "../lib/model.ts";
import { FILTERS_CLEARED, useTrackerUi } from "../lib/trackerUi.tsx";

const RAMP = ["#17181c", "#2a2f5e", "#3d4596", "#5e6ad2", "#9ba4ff"];
const level = (c: number) => (c <= 0 ? 0 : c === 1 ? 1 : c === 2 ? 2 : c <= 4 ? 3 : 4);
const YEAR = 365;
const WEEKS = 53;

type CatSort = "count" | "pct" | "gap";

function completionsLabel(c: number): string {
  return c ? `${c} ${c === 1 ? "completion" : "completions"}` : "No completions";
}

export function StatsPage() {
  const { state, problems, today } = useData();
  const [, setUi] = useTrackerUi();
  const navigate = useNavigate();
  const [hover, setHover] = useState<string | null>(null);
  const [hoverDiff, setHoverDiff] = useState<Difficulty | null>(null);
  const [catSort, setCatSort] = useState<CatSort>("count");

  const perDay = useMemo(() => {
    const map = new Map<number, number>();
    for (const p of problems) {
      for (const c of p.completions) {
        const day = dayNumber(new Date(c.ts));
        map.set(day, (map.get(day) ?? 0) + 1);
      }
    }
    return map;
  }, [problems]);
  const countAgo = (ago: number) => perDay.get(today - ago) ?? 0;

  const openTracker = (patch: { stage?: Stage; topic?: string }) => {
    setUi((u) => ({ ...u, ...FILTERS_CLEARED, ...patch }));
    navigate("/tracker");
  };
  const openProblem = (p: Problem) => navigate(problemPath(p.key));

  // ---------- totals ----------
  const total = problems.length;
  const stageCounts = STAGE_VALUES.map((s) => problems.filter((p) => p.stage === s).length);
  const solved = total - stageCounts[0];
  const pct = (n: number, of: number) => (of ? Math.round((n / of) * 100) : 0);
  const stagePct = (n: number) => (total ? Math.round((n / total) * 1000) / 10 : 0);
  const dueCount = problems.filter((p) => p.due).length;

  let yearTotal = 0;
  for (let a = 0; a < YEAR; a++) yearTotal += countAgo(a);
  let allTime = 0;
  for (const c of perDay.values()) allTime += c;

  const spark: number[] = [];
  const per = YEAR / 14;
  for (let b = 13; b >= 0; b--) {
    let s = 0;
    for (let a = Math.floor(b * per); a < Math.floor((b + 1) * per); a++) s += countAgo(a);
    spark.push(s);
  }
  const sparkMax = Math.max(1, ...spark);

  // A streak stays alive through today until the day ends without a completion
  const streakStart = countAgo(0) > 0 ? 0 : 1;
  let streak = 0;
  while (countAgo(streakStart + streak) > 0) streak++;
  let longest = 0;
  if (perDay.size) {
    const first = Math.min(...perDay.keys());
    let run = 0;
    for (let d = first; d <= today; d++) {
      run = perDay.get(d) ? run + 1 : 0;
      longest = Math.max(longest, run);
    }
  }

  // ---------- heatmap ----------
  const todayDate = dateFromDay(today);
  const gridStart = today - todayDate.getDay() - (WEEKS - 1) * 7;
  const defaultHover = `Hover a day for details · ${completionsLabel(yearTotal).toLowerCase()} in the last 12 months`;
  const gridItems: ReactNode[] = [<span key="corner" />];
  ["", "Mon", "", "Wed", "", "Fri", ""].forEach((l, i) => gridItems.push(<span key={`dow${i}`} className="heat-label">{l}</span>));
  let lastMonth = -1;
  for (let w = 0; w < WEEKS; w++) {
    const weekStart = dateFromDay(gridStart + w * 7);
    let month = "";
    // Label a month on its first week; label the first column only if that month has room before the next label
    if (weekStart.getMonth() !== lastMonth && (weekStart.getDate() <= 7 || (w === 0 && weekStart.getDate() <= 14))) {
      month = MONTHS[weekStart.getMonth()];
      lastMonth = weekStart.getMonth();
    }
    gridItems.push(
      <span key={`m${w}`} className="heat-label">
        {month}
      </span>,
    );
    for (let d = 0; d < 7; d++) {
      const day = gridStart + w * 7 + d;
      const future = day > today;
      const c = perDay.get(day) ?? 0;
      const tip = `${longDate(day)} · ${completionsLabel(c)}`;
      gridItems.push(
        <div
          key={day}
          className={future ? "cell future" : "cell"}
          title={future ? undefined : tip}
          onMouseEnter={future ? undefined : () => setHover(tip)}
          style={{ background: RAMP[level(c)] }}
        />,
      );
    }
  }

  // ---------- difficulty ----------
  const C = 2 * Math.PI * 54;
  let offset = 0;
  const diffs = (Object.keys(DIFFICULTIES) as Difficulty[]).map((name) => {
    const inDiff = problems.filter((p) => p.difficulty === name);
    const done = inDiff.filter((p) => p.stage > 0).length;
    const len = solved ? (done / solved) * C : 0;
    const arc = { name, color: DIFFICULTIES[name].color, solved: done, total: inDiff.length, len, offset };
    offset += len;
    return arc;
  });
  const hovered = diffs.find((d) => d.name === hoverDiff);

  // ---------- weekly (rolling 7-day windows ending today) ----------
  const weekly = Array.from({ length: 12 }, (_, i) => {
    const w = 11 - i;
    let s = 0;
    for (let a = w * 7; a < w * 7 + 7; a++) s += countAgo(a);
    return { s, start: today - (w * 7 + 6) };
  });
  const weekMax = Math.max(1, ...weekly.map((w) => w.s));

  // ---------- categories ----------
  const cats = state.topics.map((t) => {
    const inTopic = problems.filter((p) => p.topicSlug === t.slug);
    const done = inTopic.filter((p) => p.stage > 0).length;
    const cold = inTopic.filter((p) => p.stage === 4).length;
    return { slug: t.slug, name: t.name, total: inTopic.length, solved: done, cold, ratio: inTopic.length ? done / inTopic.length : 0 };
  });
  if (catSort === "count") cats.sort((a, b) => b.total - a.total);
  else if (catSort === "pct") cats.sort((a, b) => b.ratio - a.ratio || b.total - a.total);
  else cats.sort((a, b) => a.ratio - b.ratio || b.total - a.total);

  // ---------- lists ----------
  const latestTs = (p: Problem) => Math.max(...p.completions.map((c) => Date.parse(c.ts)));
  const recent = problems
    .filter((p) => p.times > 0)
    .sort((a, b) => latestTs(b) - latestTs(a))
    .slice(0, 8);
  const rusty = problems
    .filter((p) => (p.stage === 3 || p.stage === 4) && p.lastAgo !== null)
    .sort((a, b) => (b.lastAgo ?? 0) - (a.lastAgo ?? 0))
    .slice(0, 6);

  return (
    <div className="page">
      <header className="page-head">
        <div>
          <div className="eyebrow">Overview</div>
          <h1 className="page-title">Stats</h1>
        </div>
      </header>

      <section className="kpis">
        <div className="card lift kpi">
          <div className="kpi-label">Problems completed</div>
          <div className="kpi-value">
            <span className="big">{solved}</span>
            <span className="unit">/ {total}</span>
          </div>
          <div className="track">
            <div className="fill" style={{ width: `${pct(solved, total)}%`, background: "var(--primary)", borderRadius: 9999 }} />
          </div>
          <div className="card-note">
            {pct(solved, total)}% of the repo · {stageCounts[0]} not started
          </div>
        </div>

        <div className="card lift kpi">
          <div className="kpi-label">Completions</div>
          <div className="kpi-value">
            <span className="big">{yearTotal}</span>
            <span className="unit">last 12 months</span>
          </div>
          <div className="spark" aria-hidden="true">
            {spark.map((v, i) => (
              <div key={i} style={{ height: `${Math.round((v / sparkMax) * 100)}%`, background: i === spark.length - 1 ? "#828fff" : "#3d4596" }} />
            ))}
          </div>
          <div className="card-note">{allTime} all-time</div>
        </div>

        <div className="card lift kpi">
          <div className="kpi-label">Current streak</div>
          <div className="kpi-value">
            <span className="big">{streak}</span>
            <span className="unit">{streak === 1 ? "day" : "days"}</span>
          </div>
          <div className="strip">
            {Array.from({ length: 14 }, (_, i) => {
              const a = 13 - i;
              const c = countAgo(a);
              const inStreak = a >= streakStart && a < streakStart + streak;
              return <div key={a} title={`${longDate(today - a)} · ${completionsLabel(c)}`} style={{ background: c ? (inStreak ? "#5e6ad2" : "#3d4596") : "#18191a" }} />;
            })}
          </div>
          <div className="card-note">
            Longest streak {longest} {longest === 1 ? "day" : "days"}
          </div>
        </div>

        <div className="card lift kpi">
          <div className="kpi-label">Down cold</div>
          <div className="kpi-value">
            <span className="big">{stageCounts[4]}</span>
            <span className="unit">problems</span>
          </div>
          <div className="stacked">
            {STAGE_VALUES.map((s) => (
              <div key={s} style={{ width: `${stagePct(stageCounts[s])}%`, background: STAGES[s].bar }} />
            ))}
          </div>
          <div className="card-note">
            {pct(stageCounts[4], total)}% mastered · {dueCount} due for review
          </div>
        </div>
      </section>

      <section className="card lift heat-card">
        <div style={{ display: "flex", flexWrap: "wrap", alignItems: "center", justifyContent: "space-between", gap: 12 }}>
          <div style={{ display: "flex", flexDirection: "column", gap: 4 }}>
            <h2 className="card-title">Activity</h2>
            <div className="muted" style={{ fontSize: 13, minHeight: 18 }}>
              {hover ?? defaultHover}
            </div>
          </div>
          <div className="legend" aria-hidden="true">
            Less
            {RAMP.map((c) => (
              <span key={c} style={{ background: c }} />
            ))}
            More
          </div>
        </div>
        <div className="heat-scroll scroll" onMouseLeave={() => setHover(null)}>
          <div className="heat-grid" role="img" aria-label={`Activity heatmap: ${completionsLabel(yearTotal).toLowerCase()} in the last 12 months`}>
            {gridItems}
          </div>
        </div>
      </section>

      <section className="trio">
        <div className="card lift panel">
          <div className="card-head">
            <h2 className="card-title">By difficulty</h2>
            <span className="card-note">solved / in repo</span>
          </div>
          <div className="donut-wrap">
            <div className="donut">
              <svg width="136" height="136" viewBox="0 0 136 136" role="img" aria-label="Solved problems split by difficulty">
                <circle cx="68" cy="68" r="54" fill="none" stroke="#18191a" strokeWidth="14" />
                {diffs.map(
                  (d) =>
                    d.len > 0 && (
                      <circle
                        key={d.name}
                        className="arc"
                        cx="68"
                        cy="68"
                        r="54"
                        fill="none"
                        stroke={d.color}
                        strokeWidth={hoverDiff === d.name ? 18 : 14}
                        opacity={hoverDiff && hoverDiff !== d.name ? 0.25 : 1}
                        strokeDasharray={`${Math.max(0, d.len - (diffs.filter((x) => x.len > 0).length > 1 ? 3 : 0)).toFixed(1)} ${C.toFixed(1)}`}
                        strokeDashoffset={(-d.offset).toFixed(1)}
                        transform="rotate(-90 68 68)"
                      />
                    ),
                )}
              </svg>
              <div className="donut-center">
                <div className="v">{hovered ? `${pct(hovered.solved, hovered.total)}%` : solved}</div>
                <div className="muted" style={{ fontSize: 12 }}>
                  {hovered ? `${hovered.name} done` : "solved"}
                </div>
              </div>
            </div>
            <div className="drows">
              {diffs.map((d) => (
                <div key={d.name} className="drow" onMouseEnter={() => setHoverDiff(d.name)} onMouseLeave={() => setHoverDiff(null)}>
                  <div className="row-split">
                    <span className="label-with-mark">
                      <span className="sq" style={{ background: d.color }} />
                      {d.name}
                    </span>
                    <span className="frac">
                      {d.solved}
                      <span className="of">/{d.total}</span>
                    </span>
                  </div>
                  <div className="track" style={{ height: 4 }}>
                    <div className="fill" style={{ width: `${pct(d.solved, d.total)}%`, background: d.color }} />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        <div className="card lift panel">
          <div className="card-head">
            <h2 className="card-title">Lifecycle</h2>
          </div>
          <div className="stacked" style={{ height: 10 }}>
            {STAGE_VALUES.map((s) => (
              <div key={s} title={`${STAGES[s].name} · ${stageCounts[s]}`} style={{ width: `${stagePct(stageCounts[s])}%`, background: STAGES[s].bar }} />
            ))}
          </div>
          <div style={{ display: "flex", flexDirection: "column", gap: 2 }}>
            {STAGE_VALUES.map((s) => (
              <button key={s} type="button" className="rowlink" onClick={() => openTracker({ stage: s })}>
                <span style={{ display: "flex", alignItems: "center", gap: 10 }}>
                  <StageIcon stage={s} />
                  {STAGES[s].name}
                </span>
                <span style={{ display: "flex", gap: 12, alignItems: "center" }}>
                  <span className="mono" style={{ fontSize: 12 }}>
                    {stageCounts[s]}
                  </span>
                  <span className="mono muted" style={{ fontSize: 12, width: 40, textAlign: "right" }}>
                    {stagePct(stageCounts[s])}%
                  </span>
                </span>
              </button>
            ))}
          </div>
        </div>

        <div className="card lift panel">
          <div className="card-head">
            <h2 className="card-title">Weekly completions</h2>
            <span className="card-note">last 12 weeks</span>
          </div>
          <div className="bars">
            {weekly.map((w, i) => (
              <div key={w.start} className="barcol" title={`Week of ${shortDate(w.start)} · ${w.s}`}>
                <span className="barv">{w.s}</span>
                <div className="bar" style={{ height: `${Math.max(3, Math.round((w.s / weekMax) * 88))}%`, background: i === 11 ? "#828fff" : "#3d4596" }} />
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="card lift panel">
        <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "space-between", alignItems: "center", gap: 12 }}>
          <div style={{ display: "flex", flexDirection: "column", gap: 4 }}>
            <h2 className="card-title">By category</h2>
            <div className="cat-legend">
              <span>
                <span className="sq" style={{ background: "#4cb782" }} />
                Down cold
              </span>
              <span>
                <span className="sq" style={{ background: "#5e6ad2" }} />
                Completed, still cycling
              </span>
              <span>
                <span className="sq" style={{ background: "#23252a" }} />
                Not started
              </span>
            </div>
          </div>
          <div role="group" aria-label="Sort categories" className="seg-group pill">
            {(
              [
                ["count", "Most problems"],
                ["pct", "Most complete"],
                ["gap", "Weakest"],
              ] as const
            ).map(([key, label]) => (
              <button key={key} type="button" className={catSort === key ? "seg on" : "seg"} aria-pressed={catSort === key} onClick={() => setCatSort(key)}>
                {label}
              </button>
            ))}
          </div>
        </div>
        <div className="cats">
          {cats.map((c) => (
            <button
              key={c.slug}
              type="button"
              className="catrow"
              title={`${c.name} · ${c.solved} of ${c.total} completed · ${c.cold} down cold`}
              onClick={() => openTracker({ topic: c.slug })}
            >
              <span className="name ellipsis">{c.name}</span>
              <div className="track">
                <div className="fill" style={{ width: `${c.total ? (c.cold / c.total) * 100 : 0}%`, background: "#4cb782" }} />
                <div className="fill" style={{ width: `${c.total ? ((c.solved - c.cold) / c.total) * 100 : 0}%`, background: "#5e6ad2" }} />
              </div>
              <span className="frac">
                {c.solved}
                <span className="of">/{c.total}</span>
              </span>
            </button>
          ))}
        </div>
      </section>

      <section className="duo">
        <div className="card lift table-card">
          <div className="card-head">
            <h2 className="card-title">Recently completed</h2>
            <span className="card-note">times · last</span>
          </div>
          <div style={{ display: "flex", flexDirection: "column" }}>
            {recent.length === 0 && <div className="empty-note">No completions yet. Pass a problem with run and it shows up here.</div>}
            {recent.map((p) => (
              <button key={p.key} type="button" className="trow recent" onClick={() => openProblem(p)}>
                <StageIcon stage={p.stage} label />
                <span className="mono muted ellipsis" style={{ fontSize: 12 }}>
                  {p.id}
                </span>
                <span className="title ellipsis">{p.title}</span>
                <span className="diff-pill" style={{ color: DIFFICULTIES[p.difficulty].color }}>
                  {p.difficulty}
                </span>
                <span className="mono right" style={{ fontSize: 12, color: "var(--ink-muted)" }}>
                  ×{p.times}
                </span>
                <span className="right muted" style={{ fontSize: 12 }}>
                  {relativeDays(p.lastAgo)}
                </span>
              </button>
            ))}
          </div>
        </div>

        <div className="card lift table-card">
          <div className="card-head">
            <h2 className="card-title">Getting rusty</h2>
            <span className="card-note">mastered, untouched longest</span>
          </div>
          <div style={{ display: "flex", flexDirection: "column" }}>
            {rusty.length === 0 && <div className="empty-note">Nothing in Last Check or Down Cold yet.</div>}
            {rusty.map((p) => (
              <button key={p.key} type="button" className="trow rusty" onClick={() => openProblem(p)}>
                <StageIcon stage={p.stage} label />
                <span className="mono muted ellipsis" style={{ fontSize: 12 }}>
                  {p.id}
                </span>
                <span className="title ellipsis">{p.title}</span>
                <div className="track" style={{ height: 4 }}>
                  <div style={{ height: "100%", width: `${Math.min(100, p.lastAgo ?? 0)}%`, background: "#f2994a" }} />
                </div>
                <span className="mono right" style={{ fontSize: 12, color: "#f2994a" }}>
                  {p.lastAgo}d
                </span>
              </button>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
