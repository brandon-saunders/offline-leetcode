// Bottom-left toast for completions, with Undo. Any click anywhere (except on Undo) or Escape dismisses it.

import { createContext, use, useCallback, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { useData } from "../lib/data.tsx";
import { CheckIcon } from "./icons.tsx";

export interface ToastContent {
  message: string;
  detail?: string;
  onUndo?: () => Promise<unknown>;
}

const ToastContext = createContext<((toast: ToastContent) => void) | null>(null);

export function ToastProvider({ children }: { children: ReactNode }) {
  const [toast, setToast] = useState<(ToastContent & { id: number }) | null>(null);
  const nextId = useRef(0);
  const undoButton = useRef<HTMLButtonElement>(null);

  const show = useCallback((content: ToastContent) => setToast({ ...content, id: ++nextId.current }), []);

  useEffect(() => {
    if (!toast) return;
    const onPointerDown = (event: PointerEvent) => {
      // Let the Undo click through; any other click dismisses
      if (undoButton.current?.contains(event.target as Node)) return;
      setToast(null);
    };
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") setToast(null);
    };
    document.addEventListener("pointerdown", onPointerDown, true);
    document.addEventListener("keydown", onKeyDown);
    return () => {
      document.removeEventListener("pointerdown", onPointerDown, true);
      document.removeEventListener("keydown", onKeyDown);
    };
  }, [toast]);

  const undo = async () => {
    const current = toast;
    setToast(null);
    try {
      await current?.onUndo?.();
    } catch (err) {
      show({ message: "Could not undo", detail: err instanceof Error ? err.message : String(err) });
    }
  };

  return (
    <ToastContext value={show}>
      {children}
      {/* The live region stays mounted so screen readers announce each new toast */}
      <div className="toast-region" role="status" aria-live="polite">
        {toast && (
          <div className="toast" key={toast.id}>
            <span className="toast-icon">
              <CheckIcon />
            </span>
            <span className="toast-text">
              <span className="toast-message">{toast.message}</span>
              {toast.detail && <span className="toast-detail ellipsis">{toast.detail}</span>}
            </span>
            {toast.onUndo && (
              <button type="button" className="btn toast-undo" ref={undoButton} onClick={undo}>
                Undo
              </button>
            )}
          </div>
        )}
      </div>
    </ToastContext>
  );
}

export function useToast(): (toast: ToastContent) => void {
  const show = use(ToastContext);
  if (!show) throw new Error("useToast must be used inside <ToastProvider>");
  return show;
}

/** Shows an undoable toast when `run` logs a completion while the dashboard is open */
export function TerminalCompletionToasts() {
  const { state, byKey, act } = useData();
  const show = useToast();
  const seen = useRef<Set<string> | null>(null);

  const completions = useMemo(
    () => Object.entries(state.progress).flatMap(([key, progress]) => progress.completions.map((c) => ({ key, c }))),
    [state.progress],
  );

  useEffect(() => {
    // The first load only records what already exists
    if (seen.current === null) {
      seen.current = new Set(completions.map(({ c }) => c.id));
      return;
    }
    const added = completions.filter(({ c }) => !seen.current!.has(c.id));
    for (const { c } of added) seen.current.add(c.id);
    const fromRun = added.filter(({ c }) => c.source === "run").sort((a, b) => Date.parse(a.c.ts) - Date.parse(b.c.ts));
    const latest = fromRun.at(-1);
    if (!latest) return;
    const problem = byKey.get(latest.key);
    const extra = fromRun.length > 1 ? ` (+${fromRun.length - 1} more)` : "";
    show({
      message: "Completed from terminal" + extra,
      detail: problem ? `#${problem.id} ${problem.title}` : latest.key,
      onUndo: () => act({ type: "remove", problem: latest.key, completion: latest.c.id }),
    });
  }, [completions, byKey, act, show]);

  return null;
}
