"use client";

import { useState, useRef, useEffect } from "react";
import { FolderOpen, Play, CheckCircle, Circle, Loader2 } from "lucide-react";
import { initPipeline } from "@/api/PipelineApi";
import type { ChunkPipelineInit } from "@/type";

type LogEntry = {
  text: string;
  done: boolean;
};

export function PipelineSetup() {
  const [path, setPath] = useState("");
  const [running, setRunning] = useState(false);
  const [log, setLog] = useState<LogEntry[]>([]);
  const logContainerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const el = logContainerRef.current;
    if (el) el.scrollTop = el.scrollHeight;
  }, [log]);

  const handleRun = async () => {
    if (!path.trim() || running) return;
    setRunning(true);
    setLog([]);

    // TODO: replace each step with real SSE / websocket events from backend
    const steps = [
      "Scanning directory...",
      "Found 8 markdown files",
      "Parsing project-overview.md",
      "Parsing architecture.md",
      "Parsing api-reference.md",
      "Parsing getting-started.md",
      "Chunking documents...",
      "Generating embeddings...",
      "Storing in pgvector...",
      "Pipeline complete",
    ];

    for (const step of steps) {
      await new Promise((r) => setTimeout(r, 500));
      setLog((prev) => [...prev, { text: step, done: false }]);
      await new Promise((r) => setTimeout(r, 300));
      setLog((prev) =>
        prev.map((e, i) => (i === prev.length - 1 ? { ...e, done: true } : e))
      );
    }

    const init: ChunkPipelineInit = {rootDir: path, limit: 100, extensions: []}

   const chunkResponse =  await initPipeline(init);

   if (!chunkResponse?.ok)
    {
      // set error message toast.
      console.error("ERR", chunkResponse?.msg)
    } 

    setRunning(false);
  };

  return (
    <div className="w-full bg-card rounded-2xl p-8 flex gap-8">

      {/* Left — directory input */}
      <div className="flex flex-col gap-4 justify-center min-w-[280px]">
        <div>
          <p className="text-xs text-zinc-500 uppercase tracking-widest mb-1">Directory</p>
          <p className="text-lg text-white font-semibold">Run pipeline</p>
        </div>

        <div className="flex items-center gap-2 bg-zinc-800/60 border border-zinc-700/50 rounded-xl px-4 py-3 focus-within:border-zinc-600 transition-colors">
          <FolderOpen className="w-4 h-4 text-zinc-500 shrink-0" strokeWidth={1.5} />
          <input
            type="text"
            value={path}
            onChange={(e) => setPath(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && handleRun()}
            placeholder="/path/to/docs"
            className="flex-1 bg-transparent text-sm text-zinc-100 placeholder-zinc-600 outline-none"
          />
        </div>

        <button
          onClick={handleRun}
          disabled={!path.trim() || running}
          suppressHydrationWarning
          className="flex items-center justify-center gap-2 bg-white text-black text-sm font-medium rounded-xl px-4 py-2.5 transition-opacity hover:opacity-80 disabled:opacity-20"
        >
          {running ? (
            <Loader2 className="w-4 h-4 animate-spin" />
          ) : (
            <Play className="w-4 h-4" strokeWidth={2} />
          )}
          {running ? "Running..." : "Start pipeline"}
        </button>
      </div>

      {/* Divider */}
      <div className="w-px bg-zinc-800 self-stretch" />

      {/* Right — live log */}
      <div ref={logContainerRef} className="flex-1 flex flex-col gap-2 overflow-y-auto max-h-40">
        {log.length === 0 ? (
          <p className="text-sm text-zinc-600 my-auto">Pipeline log will appear here...</p>
        ) : (
          log.map((entry, i) => (
            <div key={i} className="flex items-center gap-2.5 text-sm">
              {entry.done ? (
                <CheckCircle className="w-3.5 h-3.5 text-emerald-400 shrink-0" strokeWidth={2} />
              ) : (
                <Loader2 className="w-3.5 h-3.5 text-zinc-500 shrink-0 animate-spin" />
              )}
              <span className={entry.done ? "text-zinc-300" : "text-zinc-500"}>
                {entry.text}
              </span>
            </div>
          ))
        )}
      </div>

    </div>
  );
}
