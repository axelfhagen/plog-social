import Link from "next/link";

interface HeaderProps {
  onLogout?: () => void;
}

export default function Header({ onLogout }: HeaderProps) {
  return (
    <header className="border-b border-gray-200 bg-white">
      <div className="max-w-2xl mx-auto px-4 py-4 flex items-center justify-between">
        <Link href="/" className="text-2xl font-bold">
          Plog
        </Link>
        {onLogout && (
          <button onClick={onLogout} className="btn btn-sm btn-secondary">
            Logg ut
          </button>
        )}
      </div>
    </header>
  );
}
