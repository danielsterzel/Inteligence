
import { FileText } from "lucide-react";

const MOCK_FILES = [
  { name: "project-overview.md",  modified: "2026-07-31", size: "12 KB", chunks: 18, linksOut: 5,  linksIn: 12 },
  { name: "architecture.md",      modified: "2026-07-28", size: "8 KB",  chunks: 11, linksOut: 9,  linksIn: 4  },
  { name: "api-reference.md",     modified: "2026-07-25", size: "34 KB", chunks: 47, linksOut: 2,  linksIn: 21 },
  { name: "getting-started.md",   modified: "2026-07-20", size: "5 KB",  chunks: 7,  linksOut: 6,  linksIn: 8  },
  { name: "changelog.md",         modified: "2026-07-18", size: "21 KB", chunks: 29, linksOut: 0,  linksIn: 3  },
  { name: "contributing.md",      modified: "2026-07-10", size: "7 KB",  chunks: 9,  linksOut: 3,  linksIn: 6  },
  { name: "deployment.md",        modified: "2026-07-02", size: "9 KB",  chunks: 13, linksOut: 7,  linksIn: 2  },
  { name: "troubleshooting.md",   modified: "2026-06-28", size: "15 KB", chunks: 22, linksOut: 11, linksIn: 9  },
];

export function MarkdownFileList() {
  return (
    <div className="mt-6 flex flex-col">
      {/* Header */}
      <div className="grid grid-cols-[2fr_110px_60px_60px_90px] gap-4 px-4 pb-2 text-xs font-medium uppercase tracking-widest text-zinc-500">
        <span>File name</span>
        <span>Last modified</span>
        <span>Size</span>
        <span>Chunks</span>
        <span>Links</span>
      </div>

      {/* Divider */}
      <div className="h-px bg-zinc-800 mb-1" />

      {/* Rows */}
      <div className="flex flex-col">
        {MOCK_FILES.map((file, i) => (
          <div
            key={i}
            className="grid grid-cols-[2fr_110px_60px_60px_90px] gap-4 items-center px-4 py-3 rounded-xl transition-colors hover:bg-zinc-800/60 cursor-pointer group"
          >
            {/* Name */}
            <div className="flex items-center gap-3 min-w-0">
              <FileText
                className="w-4 h-4 shrink-0 text-zinc-500 group-hover:text-zinc-300 transition-colors"
                strokeWidth={1.5}
              />
              <span className="truncate text-sm text-zinc-200 group-hover:text-white transition-colors">
                {file.name}
              </span>
            </div>

            {/* Modified */}
            <span className="text-sm text-zinc-500">{file.modified}</span>

            {/* Size */}
            <span className="text-sm text-zinc-500">{file.size}</span>

            {/* Chunks */}
            <span className="text-sm text-zinc-400 font-mono">{file.chunks}</span>

            {/* Links in / out */}
            <div className="flex items-center gap-2 text-xs">
              <span className="flex items-center gap-1 text-sky-400">
                <span>↗</span>
                <span className="font-mono">{file.linksOut}</span>
              </span>
              <span className="text-zinc-700">·</span>
              <span className="flex items-center gap-1 text-violet-400">
                <span>↙</span>
                <span className="font-mono">{file.linksIn}</span>
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
