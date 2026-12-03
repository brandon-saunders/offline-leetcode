import { createContext, use, useCallback, useEffect, useMemo, useState, type ReactNode } from "react";
import type { Action, ActionResult, AppState } from "../../shared/types.ts";
import { buildProblems, dayNumber, type Problem } from "./model.ts";

interface DataContextValue {
  state: AppState;
  problems: Problem[];
  byKey: Map<string, Problem>;
  /** Today's local calendar day number */
  today: number;
  /** Applies an action and resolves to the id of the event it appended */
  act: (action: Action) => Promise<string>;
}

const DataContext = createContext<DataContextValue | null>(null);

async function fetchState(): Promise<AppState> {
  const res = await fetch("/api/state");
  if (!res.ok) throw new Error(`GET /api/state failed: ${res.status}`);
  return res.json();
}

export function DataProvider({ children }: { children: ReactNode }) {
  const [state, setState] = useState<AppState | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [today, setToday] = useState(() => dayNumber(new Date()));

  const refresh = useCallback(() => {
    fetchState()
      .then((next) => {
        setState(next);
        setError(null);
      })
      .catch((err: unknown) => setError(err instanceof Error ? err.message : String(err)));
  }, []);

  useEffect(() => {
    refresh();
    // `run` writes to the log from the terminal; the server pushes "change" so the page updates itself
    const events = new EventSource("/api/events");
    events.addEventListener("change", refresh);
    // New problem folders show up on the next focus
    window.addEventListener("focus", refresh);
    // Roll "today" over at midnight
    const tick = setInterval(() => setToday(dayNumber(new Date())), 60_000);
    return () => {
      events.close();
      window.removeEventListener("focus", refresh);
      clearInterval(tick);
    };
  }, [refresh]);

  const act = useCallback(async (action: Action) => {
    const res = await fetch("/api/action", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(action),
    });
    if (!res.ok) throw new Error(`POST /api/action failed: ${res.status}`);
    const result = (await res.json()) as ActionResult;
    setState(result.state);
    return result.eventId;
  }, []);

  const value = useMemo(() => {
    if (!state) return null;
    const problems = buildProblems(state, today);
    return { state, problems, byKey: new Map(problems.map((p) => [p.key, p])), today, act };
  }, [state, today, act]);

  if (!value) {
    return (
      <div className="boot" role="status">
        {error ? `Could not load the repo: ${error}` : "Loading problems..."}
      </div>
    );
  }
  return <DataContext value={value}>{children}</DataContext>;
}

export function useData(): DataContextValue {
  const value = use(DataContext);
  if (!value) throw new Error("useData must be used inside <DataProvider>");
  return value;
}
