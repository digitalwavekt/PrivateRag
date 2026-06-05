"use client";

import { useState } from "react";
import { Upload } from "lucide-react";
import { Shell } from "@/components/shell";
import { uploadFile } from "@/lib/api";

export default function UploadPage() {
  const [status, setStatus] = useState("");
  async function onFile(file?: File) {
    if (!file) return;
    setStatus("Uploading and indexing...");
    const result = await uploadFile(file);
    setStatus(`Processed ${result.file_name}`);
  }
  return (
    <Shell>
      <h1 className="mb-4 text-2xl font-semibold">Upload</h1>
      <label className="flex h-56 cursor-pointer flex-col items-center justify-center rounded-md border border-dashed border-line bg-white">
        <Upload size={28} />
        <span className="mt-3 text-sm">PDF, DOCX, TXT, MD, CSV, XLSX, JSON, HTML</span>
        <input type="file" className="hidden" onChange={(e) => onFile(e.target.files?.[0])} />
      </label>
      <p className="mt-3 text-sm text-neutral-600">{status}</p>
    </Shell>
  );
}

