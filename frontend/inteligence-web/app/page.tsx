"use client";

import { Brain } from "lucide-react";
import { CurrentDirectory } from "@/_components/CurrentDirectory";
import { QueryModel } from "@/_components/QueryModel";
import { PipelineSetup } from "@/_components/PipelineSetup";


export default function HomePage() {
  return (
    <div className="min-h-screen bg-background">
      <div className="p-4 flex flex-col gap-6 w-full">

        {/* Title */}
        <div className="relative flex items-center gap-8 py-12 px-12 bg-card rounded-2xl overflow-hidden">
          <div className="w-72 h-72 absolute -left-8 rounded-full bg-white/5 blur-3xl pointer-events-none" />
          <Brain className="w-16 h-16 shrink-0 relative" strokeWidth={1} />
          <div className="flex flex-col gap-1 relative">
            <p className="text-xs text-zinc-500 tracking-widest uppercase">markdown file processor</p>
            <p className="text-5xl text-white font-semibold tracking-wide">Intelligence</p>
            <p className="text-zinc-500 text-base mt-1">
              My custom made <span className="text-zinc-700">RAG</span> Search pipeline
            </p>
          </div>
        </div>

        {/* Pipeline setup */}
        <PipelineSetup />

        {/* Main cards */}
        <div className="flex gap-4">
          <CurrentDirectory />
          <QueryModel />
        </div>

      </div>
    </div>
  );
}
