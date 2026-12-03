import { BrowserRouter, Route, Routes, useLocation, useNavigate, useParams } from "react-router";
import { Sidebar } from "./components/Sidebar.tsx";
import { TerminalCompletionToasts, ToastProvider } from "./components/Toast.tsx";
import { DataProvider } from "./lib/data.tsx";
import { useHotkeys } from "./lib/hotkeys.ts";
import { TrackerUiProvider } from "./lib/trackerUi.tsx";
import { ProblemPage } from "./pages/ProblemPage.tsx";
import { StatsPage } from "./pages/StatsPage.tsx";
import { FOCUS_SEARCH, TrackerPage } from "./pages/TrackerPage.tsx";

function ProblemRoute() {
  // Problem keys contain slashes, e.g. /tracker/leetcode/0042-trapping-rain-water
  const key = useParams()["*"] ?? "";
  return <ProblemPage key={key} problemKey={key} />;
}

function GlobalHotkeys() {
  const navigate = useNavigate();
  const { pathname } = useLocation();
  useHotkeys({
    s: () => navigate("/"),
    t: () => navigate("/tracker"),
    // Replace when already on the tracker so repeated presses don't stack history entries
    f: () => navigate("/tracker", { state: FOCUS_SEARCH, replace: pathname === "/tracker" }),
  });
  return null;
}

export function App() {
  return (
    <BrowserRouter>
      <DataProvider>
        <ToastProvider>
          <TerminalCompletionToasts />
          <GlobalHotkeys />
          <TrackerUiProvider>
            <div className="shell">
              <Sidebar />
              <main className="main">
                <Routes>
                  <Route path="/" element={<StatsPage />} />
                  <Route path="/tracker" element={<TrackerPage />} />
                  <Route path="/tracker/*" element={<ProblemRoute />} />
                  <Route path="*" element={<StatsPage />} />
                </Routes>
              </main>
            </div>
          </TrackerUiProvider>
        </ToastProvider>
      </DataProvider>
    </BrowserRouter>
  );
}
