import { Nav } from "@/components/nav";

export function Shell({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex min-h-screen">
      <Nav />
      <main className="flex-1 overflow-auto p-6">{children}</main>
    </div>
  );
}

