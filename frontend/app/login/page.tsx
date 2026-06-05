"use client";

import { useState } from "react";
import { LogIn } from "lucide-react";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [status, setStatus] = useState("");

  async function login() {
    setStatus("Signing in...");
    const response = await fetch(`${API_BASE}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });
    if (!response.ok) {
      setStatus("Invalid email or password");
      return;
    }
    const data = await response.json();
    localStorage.setItem("dw_access_token", data.access_token);
    localStorage.setItem("dw_refresh_token", data.refresh_token);
    window.location.href = "/";
  }

  return (
    <main className="flex min-h-screen items-center justify-center bg-panel p-6">
      <section className="w-full max-w-sm rounded-md border border-line bg-white p-5">
        <h1 className="text-xl font-semibold">Digital Wave</h1>
        <p className="mb-5 text-sm text-neutral-600">Private RAG AI Engineer</p>
        <div className="space-y-3">
          <input className="h-11 w-full rounded-md border border-line px-3" placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} />
          <input className="h-11 w-full rounded-md border border-line px-3" placeholder="Password" type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
          <button onClick={login} className="inline-flex h-11 w-full items-center justify-center gap-2 rounded-md bg-action px-4 text-sm text-white">
            <LogIn size={16} /> Sign in
          </button>
        </div>
        <p className="mt-3 text-sm text-neutral-600">{status}</p>
      </section>
    </main>
  );
}
