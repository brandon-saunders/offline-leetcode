import Prism from "prismjs";
import "prismjs/components/prism-python";
import { lazy, Suspense, useEffect, useRef, useState, type ReactNode } from "react";
import ReactMarkdown, { type Components } from "react-markdown";
import rehypeKatex from "rehype-katex";
import rehypeRaw from "rehype-raw";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import { BulbIcon } from "./icons.tsx";

// Highlight `self` like a keyword, as in the design
Prism.languages.insertBefore("python", "keyword", { self: /\bself\b/ });

const Mermaid = lazy(() => import("./Mermaid.tsx"));

interface Segment {
  text: string;
  cls: string;
}

function flatten(stream: Prism.TokenStream, types: string[], out: Segment[]): void {
  if (typeof stream === "string") {
    out.push({ text: stream, cls: types.map((t) => `tk-${t}`).join(" ") });
    return;
  }
  if (Array.isArray(stream)) {
    for (const part of stream) flatten(part, types, out);
    return;
  }
  const aliases = stream.alias ? (Array.isArray(stream.alias) ? stream.alias : [stream.alias]) : [];
  flatten(stream.content, [...types, stream.type, ...aliases], out);
}

/** Tokenized lines, so multi-line tokens (docstrings) still split cleanly for line numbers */
function highlightLines(code: string, lang: string): Segment[][] {
  const grammar = Prism.languages[lang];
  const segments: Segment[] = [];
  if (grammar) flatten(Prism.tokenize(code, grammar), [], segments);
  else segments.push({ text: code, cls: "" });

  const lines: Segment[][] = [[]];
  for (const seg of segments) {
    seg.text.split("\n").forEach((piece, i) => {
      if (i > 0) lines.push([]);
      if (piece) lines[lines.length - 1].push({ text: piece, cls: seg.cls });
    });
  }
  return lines;
}

function CopyButton({ text, lang }: { text: string; lang: string }) {
  const [status, setStatus] = useState<"" | "Copied" | "Copy failed">("");
  const timer = useRef<ReturnType<typeof setTimeout>>(undefined);
  useEffect(() => () => clearTimeout(timer.current), []);

  const copy = async () => {
    clearTimeout(timer.current);
    try {
      await navigator.clipboard.writeText(text);
      setStatus("Copied");
    } catch {
      setStatus("Copy failed");
    }
    timer.current = setTimeout(() => setStatus(""), 2000);
  };

  return (
    <span className="copy">
      <button type="button" className="btn ghost" onClick={copy}>
        {status || "Copy"}
        <span className="sr"> {lang} code</span>
      </button>
      <span className="sr" role="status">
        {status}
      </span>
    </span>
  );
}

export function CodeBlock({ code, lang }: { code: string; lang: string }) {
  const lines = highlightLines(code, lang);
  return (
    <div className="code">
      <div className="code-bar">
        <span>{lang || "text"}</span>
        <CopyButton text={code} lang={lang || "text"} />
      </div>
      <pre className="code-body scroll" tabIndex={0}>
        {lines.map((segs, i) => (
          <div className="code-line" key={i}>
            <span className="ln">{i + 1}</span>
            <span>
              {segs.length === 0
                ? " "
                : segs.map((s, j) =>
                    s.cls ? (
                      <span key={j} className={s.cls}>
                        {s.text}
                      </span>
                    ) : (
                      s.text
                    ),
                  )}
            </span>
          </div>
        ))}
      </pre>
    </div>
  );
}

interface HastNode {
  type: string;
  tagName?: string;
  value?: string;
  properties?: { className?: string[] | string };
  children?: HastNode[];
}

function textOf(node: HastNode): string {
  if (node.type === "text") return node.value ?? "";
  return (node.children ?? []).map(textOf).join("");
}

const components: Components = {
  h1: ({ children }) => <h2 className="h1">{children}</h2>,
  h2: ({ children }) => <h3 className="h2">{children}</h3>,
  h3: ({ children }) => <h4 className="h3">{children}</h4>,
  h4: ({ children }) => <h5 className="h4">{children}</h5>,
  blockquote: ({ children }) => (
    <div className="callout">
      <BulbIcon />
      <div>{children}</div>
    </div>
  ),
  table: ({ children }) => (
    <div className="table-wrap scroll">
      <table>{children}</table>
    </div>
  ),
  a: ({ href, children }) => (
    <a href={href} target={href?.startsWith("#") ? undefined : "_blank"} rel="noreferrer">
      {children}
    </a>
  ),
  // Block code: <pre><code class="language-x">; inline code never reaches `pre`
  pre: ({ node }) => {
    const codeNode = (node as HastNode | undefined)?.children?.find((c) => c.tagName === "code");
    if (!codeNode) return null;
    const className = codeNode.properties?.className;
    const classes = Array.isArray(className) ? className : className ? [className] : [];
    const lang = classes.find((c) => c.startsWith("language-"))?.slice("language-".length) ?? "";
    const code = textOf(codeNode).replace(/\n$/, "");
    if (lang === "mermaid") {
      return (
        <Suspense fallback={<CodeBlock code={code} lang="mermaid" />}>
          <Mermaid code={code} fallback={<CodeBlock code={code} lang="mermaid" />} />
        </Suspense>
      );
    }
    return <CodeBlock code={code} lang={lang} />;
  },
  code: ({ children, className }) => <code className={className?.includes("math") ? className : "ic"}>{children}</code>,
};

export function Markdown({ source }: { source: string }): ReactNode {
  return (
    <div className="md">
      <ReactMarkdown remarkPlugins={[remarkGfm, remarkMath]} rehypePlugins={[rehypeRaw, rehypeKatex]} components={components}>
        {source}
      </ReactMarkdown>
    </div>
  );
}
