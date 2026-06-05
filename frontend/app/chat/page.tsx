"use client";

import { useState } from "react";
import { Send } from "lucide-react";
import { Shell } from "@/components/shell";
import { apiFetch, Citation } from "@/lib/api";

export default function ChatPage() {
  const [input, setInput] = useState("");
  const [answer, setAnswer] = useState("");
  const [citations, setCitations] = useState<Citation[]>([]);
  const [loading, setLoading] = useState(false);

  async function ask() {
    setLoading(true);
    const data = await apiFetch<{ answer: string; citations: Citation[] }>("/chat", {
      method: "POST",
      body: JSON.stringify({ messages: [{ role: "user", content: input }], use_live_data: true }),
    });
    setAnswer(data.answer);
    setCitations(data.citations);
    setLoading(false);
  }

  return (
    <Shell>
      <div className="grid h-[calc(100vh-48px)] gap-4 lg:grid-cols-[1fr_320px]">
        <section className="flex flex-col rounded-md border border-line bg-white">
          <div className="border-b border-line p-4">
            <h1 className="text-lg font-semibold">Chat</h1>
          </div>
          <div className="flex-1 overflow-auto p-4 text-sm whitespace-pre-wrap">{answer || "Ask about uploaded documents, live sources, repositories, or architecture decisions."}</div>
          <div className="flex gap-2 border-t border-line p-3">
            <textarea className="min-h-16 flex-1 resize-none rounded-md border border-line p-3" value={input} onChange={(e) => setInput(e.target.value)} />
            <button title="Send" onClick={ask} disabled={loading || !input} className="h-12 w-12 rounded-md bg-action text-white disabled:opacity-50">
              <Send className="mx-auto" size={18} />
            </button>
          </div>
        </section>
        <aside className="rounded-md border border-line bg-white p-4">
          <h2 className="mb-3 text-base font-semibold">Sources</h2>
          <div className="space-y-2 text-xs text-neutral-700">
            {citations.map((c, index) => <div key={index} className="border-b border-line pb-2">{c.source}{c.page ? `, page ${c.page}` : ""}</div>)}
          </div>
        </aside>
      </div>
    </Shell>
  );
}

