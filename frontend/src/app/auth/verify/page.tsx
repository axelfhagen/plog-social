"use client";

import { useEffect, useState, Suspense } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { api } from "@/lib/api";
import Header from "@/components/Header";

function VerifyContent() {
  const [status, setStatus] = useState<"loading" | "existing" | "new" | "error">("loading");
  const [error, setError] = useState("");
  const [username, setUsername] = useState("");
  const [fullName, setFullName] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const router = useRouter();
  const searchParams = useSearchParams();
  const token = searchParams.get("token");

  useEffect(() => {
    if (!token) {
      setStatus("error");
      setError("Ingen gyldig token funnet");
      return;
    }

    setStatus("new");
  }, [token]);

  const handleSignup = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);
    setError("");

    try {
      // Try signup directly - backend will handle token verification
      await api.signup(token!, username, fullName || undefined);
      router.push("/feed");
    } catch (err: any) {
      setError(err.message || "Kunne ikke opprette bruker");
      setSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Header />

      <main className="flex-1 flex items-center justify-center px-4">
        <div className="w-full max-w-md">
          {status === "loading" && (
            <div className="card text-center">
              <div className="text-4xl mb-4">⏳</div>
              <p className="text-gray-600">Verifiserer...</p>
            </div>
          )}

          {status === "new" && (
            <form onSubmit={handleSignup} className="card">
              <h2 className="text-2xl font-bold mb-2">Fullfør registrering</h2>
              <p className="text-gray-600 mb-6">Velg et brukernavn for å komme i gang</p>

              <div className="mb-4">
                <label htmlFor="username" className="block text-sm font-medium mb-2">
                  Brukernavn *
                </label>
                <input
                  id="username"
                  type="text"
                  value={username}
                  onChange={(e) => setUsername(e.target.value.toLowerCase().replace(/[^a-z0-9_]/g, ""))}
                  placeholder="brukernavn"
                  className="input"
                  required
                  disabled={submitting}
                  minLength={3}
                  maxLength={20}
                />
                <p className="text-xs text-gray-500 mt-1">
                  Bare små bokstaver, tall og understrek
                </p>
              </div>

              <div className="mb-4">
                <label htmlFor="fullName" className="block text-sm font-medium mb-2">
                  Fullt navn (valgfritt)
                </label>
                <input
                  id="fullName"
                  type="text"
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  placeholder="Ola Nordmann"
                  className="input"
                  disabled={submitting}
                  maxLength={100}
                />
              </div>

              {error && (
                <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded text-red-600 text-sm">
                  {error}
                </div>
              )}

              <button
                type="submit"
                className="btn btn-primary w-full"
                disabled={submitting}
              >
                {submitting ? "Oppretter bruker..." : "Opprett bruker"}
              </button>
            </form>
          )}

          {status === "error" && (
            <div className="card text-center">
              <div className="text-4xl mb-4">❌</div>
              <h2 className="text-xl font-bold mb-2">Noe gikk galt</h2>
              <p className="text-gray-600 mb-4">{error}</p>
              <button
                onClick={() => router.push("/")}
                className="btn btn-primary"
              >
                Tilbake til forsiden
              </button>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

export default function VerifyPage() {
  return (
    <Suspense fallback={
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="text-4xl mb-4">⏳</div>
          <p className="text-gray-600">Laster...</p>
        </div>
      </div>
    }>
      <VerifyContent />
    </Suspense>
  );
}
