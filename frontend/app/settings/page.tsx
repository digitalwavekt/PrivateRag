import { Shell } from "@/components/shell";
import { Panel } from "@/components/panel";

export default function SettingsPage() {
  return <Shell><Panel title="Model Settings"><p className="text-sm text-neutral-600">Configure vLLM base URL, coder model, embedding model, reranker, rate limits, and trusted hosts via environment variables.</p></Panel></Shell>;
}

