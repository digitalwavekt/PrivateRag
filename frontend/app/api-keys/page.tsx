import { Shell } from "@/components/shell";
import { Panel } from "@/components/panel";

export default function ApiKeysPage() {
  return <Shell><Panel title="VS Code API Keys"><p className="text-sm text-neutral-600">Create hashed user API keys from /api/admin/api-keys and use them with Continue, Cline, or OpenAI-compatible clients.</p></Panel></Shell>;
}

