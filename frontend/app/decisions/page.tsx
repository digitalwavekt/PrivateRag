"use client";

import { useState } from "react";
import { ListChecks } from "lucide-react";
import { Shell } from "@/components/shell";
import { apiFetch } from "@/lib/api";

export default function DecisionsPage() {
  const [prompt, setPrompt] = useState("");
  const [result, setResult] = useState("");
  async function decide() {
    const data = await apiFetch<unknown>("/decision", { method: "POST", body: JSON.stringify({ prompt }) });
    setResult(JSON.stringify(data, null, 2));
  }
  return (
    <Shell>
      <h1 className="mb-4 text-2xl font-semibold">Decisions</h1>
      <textarea className="h-32 w-full resize-none rounded-md border border-line p-3" value={prompt} onChange={(e) => setPrompt(e.target.value)} />
      <button onClick={decide} className="mt-3 inline-flex h-10 items-center gap-2 rounded-md bg-action px-4 text-sm text-white"><ListChecks size={16} /> Decide</button>
      <pre className="mt-4 overflow-auto rounded-md border border-line bg-white p-4 text-xs">{result}</pre>
    </Shell>
  );
}

