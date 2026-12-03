import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";
import { trackerApi } from "./server/plugin.ts";

// One process serves the UI and the /api routes that read the repo and the progress log
export default defineConfig({
  plugins: [react(), trackerApi()],
  server: { port: 5317, strictPort: true },
  preview: { port: 5317, strictPort: true },
});
