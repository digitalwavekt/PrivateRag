import { Shell } from "@/components/shell";
import { Panel } from "@/components/panel";

export default function Dashboard() {
  return (
    <Shell>
      <div className="mb-6">
        <h1 className="text-2xl font-semibold">Engineering Workspace</h1>
        <p className="text-sm text-neutral-600">Documents, repos, live sources, decisions, and VS Code access in one private system.</p>
      </div>
      <div className="grid gap-4 lg:grid-cols-3">
        <Panel title="RAG Status"><p className="text-sm text-neutral-600">Qdrant collections: workspace_documents, live_sources, codebase_chunks, project_memory.</p></Panel>
        <Panel title="Agent Modes"><p className="text-sm text-neutral-600">Chat, Document Q&A, Live Research, Code Review, Bug Fix, Architecture, Security, DevOps, Data Analysis.</p></Panel>
        <Panel title="Production Guardrails"><p className="text-sm text-neutral-600">RBAC, API keys, freshness checks, prompt-injection scoring, audit logs, backups.</p></Panel>
      </div>
    </Shell>
  );
}

