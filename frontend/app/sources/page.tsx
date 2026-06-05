"use client";

import { useState } from "react";
import { RefreshCw } from "lucide-react";
import { Shell } from "@/components/shell";
import { apiFetch } from "@/lib/api";

export default function SourcesPage() {
  const [url, setUrl] = useState("");
  const [status, setStatus] = useState("");
  async function ingest() {
    setStatus("Fetching...");
    const result = await apiFetch<{ source_id: string }>("/ingest/url", { method: "POST", body: JSON.stringify({ url }) });
    setStatus(`Indexed source ${result.source_id}`);
  }
  return (
    <Shell>
      <h1 className="mb-4 text-2xl font-semibold">Live Sources</h1>
      <div className="flex gap-2">
        <input className="h-11 flex-1 rounded-md border border-line px-3" placeholder="https://docs.example.com/page" value={url} onChange={(e) => setUrl(e.target.value)} />
        <button title="Fetch" onClick={ingest} className="h-11 w-11 rounded-md bg-action text-white"><RefreshCw className="mx-auto" size={18} /></button>
      </div>
      <p className="mt-3 text-sm text-neutral-600">{status}</p>
    </Shell>
  );
}

