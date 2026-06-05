import { Shell } from "@/components/shell";
import { Panel } from "@/components/panel";

export default function UsersPage() {
  return <Shell><Panel title="Admin Users"><p className="text-sm text-neutral-600">Admins can create selected users with admin, developer, analyst, or viewer roles through /api/admin/users.</p></Panel></Shell>;
}

