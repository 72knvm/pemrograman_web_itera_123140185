import { Navigate, NavLink, Route, Routes } from "react-router-dom";
import Home from "./pages/Home";
import Stats from "./pages/Stats";

export default function App() {
  return (
    <>
      <header className="header">
        <div className="wrap nav-wrap">
          <span className="brand">
            <svg viewBox="0 0 24 24" width="25" height="25" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.5">
              <path d="M3 5h5c2 0 4 1.3 4 3v12c0-1.7-2-3-4-3H3V5Zm18 0h-5c-2 0-4 1.3-4 3v12c0-1.7 2-3 4-3h5V5Z" />
            </svg>
            Rak Buku Pribadi
          </span>
          <nav aria-label="Menu utama">
            <NavLink to="/" end>Koleksi</NavLink>
            <NavLink to="/statistik">Statistik</NavLink>
          </nav>
        </div>
      </header>
      <main className="wrap main-content">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/statistik" element={<Stats />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </>
  );
}
