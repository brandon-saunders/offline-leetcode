// Vite plugin that serves the dashboard API from the same dev server:
//   GET  /api/state            problems, topics and replayed progress
//   GET  /api/docs?folder=...  the three markdown files of one problem
//   POST /api/action           { type: "complete" | "stage" | "remove", problem, stage?, completion? }
//                              -> { state, eventId }
//   GET  /api/events           server-sent events; "change" fires when the progress log changes

import { mkdirSync, watch } from "node:fs";
import type { IncomingMessage, ServerResponse } from "node:http";
import type { Connect, Plugin } from "vite";
import type { Action, ActionResult, AppState } from "../shared/types.ts";
import { appendAction, readProgress, TRACKER_DIR } from "./progress.ts";
import { displayRepoPath, readDocs, scanRepo } from "./repo.ts";

const clients = new Set<ServerResponse>();
let watching = false;

function startWatching(): void {
  if (watching) return;
  watching = true;
  mkdirSync(TRACKER_DIR, { recursive: true });
  let timer: NodeJS.Timeout | undefined;
  // `run` appends to the log from another process; tell open pages to refetch
  watch(TRACKER_DIR, () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      for (const res of clients) res.write("event: change\ndata: {}\n\n");
    }, 120);
  });
}

function state(): AppState {
  const { problems, topics } = scanRepo();
  return { repoPath: displayRepoPath(), problems, topics, progress: readProgress() };
}

function sendJson(res: ServerResponse, status: number, body: unknown): void {
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(body));
}

async function readBody(req: IncomingMessage): Promise<unknown> {
  const chunks: Buffer[] = [];
  for await (const chunk of req) chunks.push(chunk as Buffer);
  return JSON.parse(Buffer.concat(chunks).toString("utf8") || "{}");
}

function isAction(value: unknown, problemKeys: Set<string>): value is Action {
  if (typeof value !== "object" || value === null) return false;
  const action = value as Record<string, unknown>;
  if (typeof action.problem !== "string" || !problemKeys.has(action.problem)) return false;
  if (action.type === "complete") return true;
  if (action.type === "remove") {
    // Only completions that currently count for this problem can be removed
    const completions = readProgress()[action.problem]?.completions ?? [];
    return typeof action.completion === "string" && completions.some((c) => c.id === action.completion);
  }
  return action.type === "stage" && typeof action.stage === "number" && [0, 1, 2, 3, 4].includes(action.stage);
}

const handler: Connect.NextHandleFunction = (req, res, next) => {
  const url = new URL(req.url ?? "/", "http://localhost");
  if (!url.pathname.startsWith("/api/")) return next();

  const route = `${req.method} ${url.pathname}`;
  void (async () => {
    try {
      switch (route) {
        case "GET /api/state":
          return sendJson(res, 200, state());
        case "GET /api/docs":
          return sendJson(res, 200, readDocs(url.searchParams.get("folder") ?? ""));
        case "POST /api/action": {
          const body = await readBody(req);
          const keys = new Set(scanRepo().problems.map((p) => p.key));
          if (!isAction(body, keys)) return sendJson(res, 400, { error: "Invalid action" });
          const eventId = appendAction(body);
          return sendJson(res, 200, { state: state(), eventId } satisfies ActionResult);
        }
        case "GET /api/events": {
          startWatching();
          res.writeHead(200, { "Content-Type": "text/event-stream", "Cache-Control": "no-store", Connection: "keep-alive" });
          res.write("retry: 2000\n\n");
          clients.add(res);
          req.on("close", () => clients.delete(res));
          return;
        }
        default:
          return sendJson(res, 404, { error: `No route for ${route}` });
      }
    } catch (error) {
      sendJson(res, 500, { error: error instanceof Error ? error.message : String(error) });
    }
  })();
};

export function trackerApi(): Plugin {
  return {
    name: "tracker-api",
    configureServer(server) {
      startWatching();
      server.middlewares.use(handler);
    },
    configurePreviewServer(server) {
      startWatching();
      server.middlewares.use(handler);
    },
  };
}
