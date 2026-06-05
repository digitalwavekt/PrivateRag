import Link from "next/link";
import { BarChart3, Bot, Database, FileUp, GitBranch, KeyRound, ListChecks, LogIn, Logs, Settings, Shield, Users } from "lucide-react";

const items = [
  ["Dashboard", "/", BarChart3],
  ["Chat", "/chat", Bot],
  ["Upload", "/upload", FileUp],
  ["Documents", "/documents", Database],
  ["Live Sources", "/sources", ListChecks],
  ["Repositories", "/repositories", GitBranch],
  ["Decisions", "/decisions", Shield],
  ["Users", "/admin/users", Users],
  ["Audit Logs", "/admin/audit-logs", Logs],
  ["API Keys", "/api-keys", KeyRound],
  ["Settings", "/settings", Settings],
  ["Login", "/login", LogIn],
] as const;

export function Nav() {
  return (
    <aside className="flex min-h-screen w-64 flex-col border-r border-line bg-white px-3 py-4">
      <div className="mb-5 px-2">
        <div className="text-sm font-semibold">Digital Wave</div>
        <div className="text-xs text-neutral-500">Private RAG AI Engineer</div>
      </div>
      <nav className="space-y-1">
        {items.map(([label, href, Icon]) => (
          <Link key={href} href={href} className="flex h-10 items-center gap-3 rounded-md px-3 text-sm hover:bg-panel">
            <Icon size={17} />
            <span>{label}</span>
          </Link>
        ))}
      </nav>
    </aside>
  );
}
