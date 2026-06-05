import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "DW Private RAG AI Engineer",
  description: "Private RAG, coding agent, and decision support platform",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

