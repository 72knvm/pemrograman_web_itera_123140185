import { STATUSES } from "../books";
import { useBooks } from "../context/BookContext";
import useBookStats from "../hooks/useBookStats";

export default function Stats() {
  const { books } = useBooks();
  const { counts, total } = useBookStats(books);

  return (
    <>
      <h1>Statistik rak</h1>
      <section className="editor stats" aria-labelledby="stats-heading">
        <h2 id="stats-heading">{total} buku dalam koleksi</h2>
        <dl>
          {STATUSES.map(({ id, label }) => (
            <div key={id}>
              <dt>{label}</dt>
              <dd>
                <span>{counts[id]} buku</span>
                <meter min="0" max={total || 1} value={counts[id]} aria-label={label} />
              </dd>
            </div>
          ))}
        </dl>
      </section>
    </>
  );
}
