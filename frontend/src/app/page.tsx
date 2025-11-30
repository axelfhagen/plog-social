"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/lib/api";
import Header from "@/components/Header";

export default function HomePage() {
  const [email, setEmail] = useState("");
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const router = useRouter();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setMessage("");

    try {
      await api.requestMagicLink(email);
      setMessage("Sjekk e-posten din for innloggingslenke!");
    } catch (err: any) {
      setMessage(err.message || "Noe gikk galt");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Header />

      <main className="flex-1 flex items-center justify-center px-4">
        <div className="w-full max-w-md">
          <div className="card">
            <h1 className="text-3xl font-bold mb-2">Velkommen til Plog</h1>
            <p className="text-gray-600 mb-6">
              Logg inn med e-post for å komme i gang
            </p>

            <form onSubmit={handleSubmit}>
              <div className="mb-4">
                <label htmlFor="email" className="block text-sm font-medium mb-2">
                  E-postadresse
                </label>
                <input
                  id="email"
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="din@epost.no"
                  className="input"
                  required
                  disabled={loading}
                />
              </div>

              {message && (
                <div className="mb-4 p-3 bg-gray-50 border border-gray-200 rounded text-sm">
                  {message}
                </div>
              )}

              <button
                type="submit"
                className="btn btn-primary w-full"
                disabled={loading}
              >
                {loading ? "Sender..." : "Send innloggingslenke"}
              </button>
            </form>
          </div>
        </div>
      </main>
    </div>
  );
}
