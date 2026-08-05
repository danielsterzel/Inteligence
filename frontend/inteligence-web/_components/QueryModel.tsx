"use client";

import { useState, useRef, useEffect } from "react";
import { ArrowUp, Brain, Loader2 } from "lucide-react";

type Message = {
  role: "user" | "assistant";
  content: string;
};

export function QueryModel() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  const handleSubmit = async () => {
    const query = input.trim();
    if (!query || loading) return;

    setMessages((prev) => [...prev, { role: "user", content: query }]);
    setInput("");
    setLoading(true);

    // TODO: replace with real API call
    // await new Promise((r) => {});
    
    const res = await fetch("http://127.0.0.1:8000/pipeline/rag", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        text: query
      })
    });

    if(!res.ok)
      {
        throw new Error(`HTTP ${res.status}`);
      }

      const data = await res.json()
  

    setMessages((prev) => [
      ...prev,
      {
        role: "assistant",
        content: data.answer
      },
    ]);
    setLoading(false);
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSubmit();
    }
  };

  return (
    <div className="bg-card rounded-2xl p-8 flex-[2] flex flex-col gap-6 min-h-[500px]">

      {/* Header */}
      <div className="flex items-center gap-3">
        <Brain className="w-5 h-5 text-zinc-400" strokeWidth={1.5} />
        <div>
          <p className="text-xs text-zinc-500 uppercase tracking-widest">RAG pipeline</p>
          <p className="text-xl text-white font-semibold tracking-wide">Query</p>
        </div>
      </div>

      {/* Output */}
      <div className="flex-1 overflow-y-auto flex flex-col gap-4 pr-1">
        {messages.length === 0 && !loading ? (
          <div className="flex-1 flex flex-col items-center justify-center text-center gap-3 py-16 text-zinc-600">
            <Brain className="w-10 h-10" strokeWidth={0.75} />
            <p className="text-sm">Ask anything about your documents</p>
          </div>
        ) : (
          messages.map((msg, i) =>
            msg.role === "user" ? (
              <div key={i} className="flex justify-end">
                <div className="bg-zinc-800 text-zinc-100 text-sm rounded-2xl rounded-tr-sm px-4 py-3 max-w-[75%]">
                  {msg.content}
                </div>
              </div>
            ) : (
              <div key={i} className="flex gap-3 items-start">
                <div className="mt-1 shrink-0 w-6 h-6 rounded-full bg-zinc-800 flex items-center justify-center">
                  <Brain className="w-3.5 h-3.5 text-zinc-400" strokeWidth={1.5} />
                </div>
                <div className="text-sm text-zinc-300 leading-relaxed pt-1">
                  {msg.content}
                </div>
              </div>
            )
          )
        )}

        {loading && (
          <div className="flex gap-3 items-start">
            <div className="mt-1 shrink-0 w-6 h-6 rounded-full bg-zinc-800 flex items-center justify-center">
              <Brain className="w-3.5 h-3.5 text-zinc-400" strokeWidth={1.5} />
            </div>
            <div className="flex items-center gap-2 pt-2">
              <Loader2 className="w-4 h-4 text-zinc-500 animate-spin" />
              <span className="text-sm text-zinc-500">Thinking...</span>
            </div>
          </div>
        )}

        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div className="flex items-end gap-3 bg-zinc-800/60 border border-zinc-700/50 rounded-2xl px-4 py-3 focus-within:border-zinc-600 transition-colors">
        <textarea
          rows={1}
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Ask a question about your documents..."
          className="flex-1 bg-transparent text-sm text-zinc-100 placeholder-zinc-500 resize-none outline-none max-h-40 leading-relaxed"
        />
        <button
          onClick={handleSubmit}
          disabled={!input.trim() || loading}
          className="shrink-0 w-8 h-8 rounded-xl bg-white flex items-center justify-center transition-opacity disabled:opacity-20 hover:opacity-80"
        >
          <ArrowUp className="w-4 h-4 text-black" strokeWidth={2} />
        </button>
      </div>

    </div>
  );
}
