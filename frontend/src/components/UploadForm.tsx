"use client";

import { useState } from "react";
import { api } from "@/lib/api";

interface UploadFormProps {
  onUploadSuccess: () => void;
}

export default function UploadForm({ onUploadSuccess }: UploadFormProps) {
  const [image, setImage] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [caption, setCaption] = useState("");
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");

  const handleImageChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      if (file.size > 10 * 1024 * 1024) {
        setError("Bildet er for stort (maks 10MB)");
        return;
      }

      setImage(file);
      setError("");

      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result as string);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!image) return;

    setUploading(true);
    setError("");

    try {
      await api.uploadPost(image, caption || undefined);
      setImage(null);
      setPreview(null);
      setCaption("");
      onUploadSuccess();
    } catch (err: any) {
      setError(err.message || "Kunne ikke laste opp bildet");
    } finally {
      setUploading(false);
    }
  };

  const handleCancel = () => {
    setImage(null);
    setPreview(null);
    setCaption("");
    setError("");
  };

  return (
    <div className="card">
      <h2 className="text-xl font-bold mb-4">Last opp bilde</h2>

      {!preview ? (
        <div>
          <label
            htmlFor="image-upload"
            className="block w-full p-8 border-2 border-dashed border-gray-300 rounded text-center cursor-pointer hover:border-gray-400 transition-colors"
          >
            <div className="text-4xl mb-2">📷</div>
            <p className="text-gray-600">Klikk for å velge bilde</p>
            <p className="text-xs text-gray-500 mt-1">Maks 10MB</p>
          </label>
          <input
            id="image-upload"
            type="file"
            accept="image/*"
            onChange={handleImageChange}
            className="hidden"
          />
        </div>
      ) : (
        <form onSubmit={handleSubmit}>
          <div className="mb-4">
            <img
              src={preview}
              alt="Preview"
              className="w-full rounded"
              style={{ maxHeight: "400px", objectFit: "contain" }}
            />
          </div>

          <div className="mb-4">
            <label htmlFor="caption" className="block text-sm font-medium mb-2">
              Bildetekst (valgfritt)
            </label>
            <textarea
              id="caption"
              value={caption}
              onChange={(e) => setCaption(e.target.value)}
              placeholder="Skriv noe om bildet..."
              className="input"
              rows={3}
              disabled={uploading}
              maxLength={500}
            />
          </div>

          {error && (
            <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded text-red-600 text-sm">
              {error}
            </div>
          )}

          <div className="flex gap-2">
            <button
              type="submit"
              className="btn btn-primary flex-1"
              disabled={uploading}
            >
              {uploading ? "Laster opp..." : "Last opp"}
            </button>
            <button
              type="button"
              onClick={handleCancel}
              className="btn btn-secondary"
              disabled={uploading}
            >
              Avbryt
            </button>
          </div>
        </form>
      )}
    </div>
  );
}
