import { useEffect, useId, useRef, useState, useSyncExternalStore, type ReactNode, type TransitionEvent } from "react";
import { NavLink, useLocation, useNavigate } from "react-router";
import type { Collection, Stage } from "../../shared/types.ts";
import { useData } from "../lib/data.tsx";
import { STAGE_VALUES, STAGES } from "../lib/model.ts";
import { useHotkeys } from "../lib/hotkeys.ts";
import { FILTERS_CLEARED, useTrackerUi } from "../lib/trackerUi.tsx";
import { ListIcon, LogoGlyph, SidebarIcon, StatsIcon } from "./icons.tsx";
import { StageIcon } from "./StageIcon.tsx";

// Always shown on the tracker, even before a collection has problems
const SECTIONS: { collection: Collection; label: string }[] = [
  { collection: "leetcode", label: "Topics" },
  { collection: "oa", label: "OA prep" },
  { collection: "project", label: "Project-based" },
];

type OpenSections = Record<Collection, boolean>;
const DEFAULT_OPEN: OpenSections = { leetcode: true, oa: true, project: false };
const STORAGE_KEY = "dsa-tracker:sidebar";
const COLLAPSED_KEY = "dsa-tracker:sidebar-collapsed";
// Must match the sticky-sidebar breakpoint in styles.css; below it the sidebar stacks on top and never collapses
const WIDE_QUERY = "(min-width: 800px)";
// Short delay so sweeping the cursor past the left edge doesn't flash the sidebar open
const PEEK_DELAY_MS = 120;
// Fallback for the close animation (0.2s in styles.css) in case transitionend never fires
const PEEK_CLOSE_FALLBACK_MS = 300;
const REDUCED_MOTION_QUERY = "(prefers-reduced-motion: reduce)";

// "closing" keeps the full content rendered while the panel slides back to the rail width,
// then swaps to the icon-only rail once the width transition ends
type Peek = "closed" | "open" | "closing";

function loadOpen(): OpenSections {
  try {
    return { ...DEFAULT_OPEN, ...(JSON.parse(localStorage.getItem(STORAGE_KEY) ?? "{}") as Partial<OpenSections>) };
  } catch {
    return DEFAULT_OPEN;
  }
}

function subscribeWide(onChange: () => void) {
  const query = window.matchMedia(WIDE_QUERY);
  query.addEventListener("change", onChange);
  return () => query.removeEventListener("change", onChange);
}

function useWide(): boolean {
  return useSyncExternalStore(subscribeWide, () => window.matchMedia(WIDE_QUERY).matches);
}

export function Sidebar() {
  const { state, problems } = useData();
  const [ui, setUi] = useTrackerUi();
  const navigate = useNavigate();
  const { pathname } = useLocation();
  const onTracker = pathname.startsWith("/tracker");
  const onTrackerIndex = pathname === "/tracker" || pathname === "/tracker/";
  const [open, setOpen] = useState(loadOpen);
  useEffect(() => localStorage.setItem(STORAGE_KEY, JSON.stringify(open)), [open]);

  const [collapsed, setCollapsed] = useState(() => localStorage.getItem(COLLAPSED_KEY) === "1");
  useEffect(() => localStorage.setItem(COLLAPSED_KEY, collapsed ? "1" : "0"), [collapsed]);
  const wide = useWide();
  const isCollapsed = collapsed && wide;
  // While collapsed, hovering temporarily opens the sidebar over the page
  const [peek, setPeek] = useState<Peek>("closed");
  const peekTimer = useRef<number>(undefined);
  useEffect(() => () => window.clearTimeout(peekTimer.current), []);
  const rail = isCollapsed && peek === "closed";
  const navClass = rail ? "sidebar rail" : isCollapsed && peek === "open" ? "sidebar peek" : "sidebar";

  const toggleCollapsed = () => {
    window.clearTimeout(peekTimer.current);
    setPeek("closed");
    setCollapsed((c) => !c);
  };
  useHotkeys({ "[": toggleCollapsed });

  const startPeek = () => {
    if (!isCollapsed) return;
    window.clearTimeout(peekTimer.current);
    // Re-entering mid-close reverses straight away instead of waiting out the delay
    if (peek === "closing") setPeek("open");
    else peekTimer.current = window.setTimeout(() => setPeek("open"), PEEK_DELAY_MS);
  };
  const finishClose = () => {
    window.clearTimeout(peekTimer.current);
    setPeek("closed");
  };
  const endPeek = () => {
    window.clearTimeout(peekTimer.current);
    if (peek !== "open" || window.matchMedia(REDUCED_MOTION_QUERY).matches) {
      setPeek("closed");
      return;
    }
    setPeek("closing");
    peekTimer.current = window.setTimeout(finishClose, PEEK_CLOSE_FALLBACK_MS);
  };
  const onNavTransitionEnd = (event: TransitionEvent<HTMLElement>) => {
    if (peek === "closing" && event.target === event.currentTarget && event.propertyName === "width") finishClose();
  };

  const openStage = (stage: Stage) => {
    setUi((prev) => ({ ...prev, ...FILTERS_CLEARED, stage }));
    navigate("/tracker");
  };

  const pickTopic = (slug: string) => {
    const on = onTrackerIndex && ui.topic === slug;
    setUi((prev) => ({ ...prev, topic: on ? "" : slug }));
    if (!onTrackerIndex) navigate("/tracker");
  };

  const toggleLabel = isCollapsed ? "Expand sidebar" : "Collapse sidebar";

  return (
    <div className={isCollapsed ? "side-slot collapsed" : "side-slot"} onMouseEnter={startPeek} onMouseLeave={endPeek}>
      <nav aria-label="Primary" className={navClass} onTransitionEnd={onNavTransitionEnd}>
        <div className="brand">
          {!rail && (
            <>
              <div className="brand-mark">
                <LogoGlyph />
              </div>
              DSA Tracker
            </>
          )}
          {wide && (
            <button
              type="button"
              className="side-collapse"
              aria-label={toggleLabel}
              aria-expanded={!isCollapsed}
              title={`${toggleLabel} ([)`}
              onClick={toggleCollapsed}
            >
              <SidebarIcon />
            </button>
          )}
        </div>

        <div className="side-group">
          <NavLink
            to="/"
            end
            className={({ isActive }) => (isActive ? "nav-item on" : "nav-item")}
            aria-label={rail ? "Stats" : undefined}
            title={rail ? "Stats (s)" : undefined}
          >
            <StatsIcon />
            {!rail && "Stats"}
          </NavLink>
          <NavLink
            to="/tracker"
            className={() => (onTracker ? "nav-item on" : "nav-item")}
            aria-label={rail ? "Tracker" : undefined}
            title={rail ? "Tracker (t)" : undefined}
          >
            <ListIcon />
            {!rail && "Tracker"}
          </NavLink>
        </div>

        {onTracker && !rail && (
          <div className="side-sections">
            {SECTIONS.map(({ collection, label }) => {
              const topics = state.topics.filter((t) => t.collection === collection);
              const inSection = problems.filter((p) => p.collection === collection);
              return (
                <SideSection
                  key={collection}
                  label={label}
                  count={inSection.length ? `${inSection.filter((p) => p.stage > 0).length}/${inSection.length}` : undefined}
                  open={open[collection]}
                  onToggle={() => setOpen((prev) => ({ ...prev, [collection]: !prev[collection] }))}
                >
                  {topics.length === 0 ? (
                    <div className="side-empty">No Problems Yet</div>
                  ) : (
                    topics.map((topic) => {
                      const inTopic = problems.filter((p) => p.topicSlug === topic.slug);
                      const on = onTrackerIndex && ui.topic === topic.slug;
                      return (
                        <button
                          key={topic.slug}
                          type="button"
                          className={on ? "nav-item split on" : "nav-item split"}
                          aria-pressed={on}
                          onClick={() => pickTopic(topic.slug)}
                        >
                          <span className="ellipsis">{topic.name}</span>
                          <span className="count small">
                            {inTopic.filter((p) => p.stage > 0).length}/{inTopic.length}
                          </span>
                        </button>
                      );
                    })
                  )}
                </SideSection>
              );
            })}
          </div>
        )}

        {!onTracker && (
          <div className="side-group">
            {/* Rail keeps a same-height spacer so the stage icons don't jump when the sidebar peeks open */}
            {rail ? <div className="side-label rail-sep" aria-hidden="true" /> : <div className="side-label">Lifecycle</div>}
            {STAGE_VALUES.map((stage) => {
              const count = problems.filter((p) => p.stage === stage).length;
              const name = STAGES[stage].name;
              return rail ? (
                <button
                  type="button"
                  key={stage}
                  className="nav-item"
                  aria-label={`${name}: ${count}`}
                  title={`${name} · ${count}`}
                  onClick={() => openStage(stage)}
                >
                  <StageIcon stage={stage} />
                </button>
              ) : (
                <button type="button" key={stage} className="nav-item split" onClick={() => openStage(stage)}>
                  <span style={{ display: "flex", alignItems: "center", gap: 10 }}>
                    <StageIcon stage={stage} />
                    {name}
                  </span>
                  <span className="count">{count}</span>
                </button>
              );
            })}
          </div>
        )}

        {!rail && (
          <div className="side-footer">
            <div className="mono" style={{ color: "var(--ink-muted)" }}>
              {state.repoPath}
            </div>
            <div className="muted">{problems.length} problems · live from repo</div>
          </div>
        )}
      </nav>
    </div>
  );
}

function SideSection({
  label,
  count,
  open,
  onToggle,
  children,
}: {
  label: string;
  count?: string;
  open: boolean;
  onToggle: () => void;
  children: ReactNode;
}) {
  const listId = useId();
  return (
    <div className={open ? "side-section open" : "side-section"}>
      <button type="button" className="side-toggle" aria-expanded={open} aria-controls={listId} onClick={onToggle}>
        <svg className="chev" width="10" height="10" viewBox="0 0 10 10" aria-hidden="true" style={{ transform: `rotate(${open ? 90 : 0}deg)` }}>
          <path d="M3.5 2l3 3-3 3" stroke="currentColor" strokeWidth="1.5" fill="none" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
        <span>{label}</span>
        {count && <span className="count small">{count}</span>}
      </button>
      {open && (
        <div id={listId} className="side-scroll scroll">
          {children}
        </div>
      )}
    </div>
  );
}
