// Loaded lazily: mermaid is large and only a few solution files use it
import mermaid from "mermaid";
import { useEffect, useId, useState, type ReactNode } from "react";

mermaid.initialize({
  startOnLoad: false,
  theme: "dark",
  securityLevel: "strict",
  fontFamily: "Inter Variable, Inter, system-ui, sans-serif",
  themeVariables: {
    background: "#08090a",
    primaryColor: "#141516",
    primaryTextColor: "#f7f8f8",
    primaryBorderColor: "#34343a",
    lineColor: "#8a8f98",
    edgeLabelBackground: "#08090a",
    tertiaryColor: "#0f1011",
  },
});

export default function Mermaid({ code, fallback }: { code: string; fallback: ReactNode }) {
  const id = "mermaid-" + useId().replace(/[^a-zA-Z0-9]/g, "");
  const [svg, setSvg] = useState<string | null>(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    let live = true;
    mermaid
      .render(id, code)
      .then((result) => live && setSvg(result.svg))
      .catch(() => live && setFailed(true));
    return () => {
      live = false;
    };
  }, [id, code]);

  if (failed || !svg) return fallback;
  // mermaid sanitizes its own output under securityLevel "strict"
  return <div className="mermaid-box" dangerouslySetInnerHTML={{ __html: svg }} />;
}
