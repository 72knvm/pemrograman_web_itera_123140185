import { useState } from "react";
import BookForm from "../components/BookForm";
import BookFilter from "../components/BookFilter";
import BookList from "../components/BookList";
import { useBooks } from "../context/BookContext";

export default function Home() {
  const { books, storageError, addBook, updateBook, deleteBook } = useBooks();
  const [editing, setEditing] = useState(null);
  const [query, setQuery] = useState("");
  const [status, setStatus] = useState("");

  // Filter dan pencarian bekerja bersama tanpa mengubah isi koleksi.
  const needle = query.trim().toLocaleLowerCase("id-ID");
  const visible = books.filter((book) => (
    (!status || book.status === status)
    && [book.title, book.author].some((value) => value.toLocaleLowerCase("id-ID").includes(needle))
  ));

  function save(values) {
    if (editing) {
      updateBook(editing.id, values);
      setEditing(null);
    } else {
      addBook(values);
    }
  }

  function remove(id) {
    deleteBook(id);
    if (editing?.id === id) setEditing(null);
  }

  return (
    <>
      <h1>Koleksi buku</h1>
      {storageError && <p className="error" role="status">{storageError}</p>}
      <div className="library-grid">
        <section className="editor" aria-labelledby="form-heading">
          <h2 id="form-heading">{editing ? "Edit buku" : "Catat buku"}</h2>
          <BookForm key={editing?.id ?? "new"} book={editing} onSave={save} onCancel={() => setEditing(null)} />
        </section>
        <section className="collection" aria-labelledby="collection-heading">
          <div className="section-heading">
            <h2 id="collection-heading">Daftar buku</h2>
            <span aria-live="polite">{visible.length} buku</span>
          </div>
          <BookFilter query={query} status={status} onQueryChange={setQuery} onStatusChange={setStatus} />
          <BookList books={visible} onEdit={setEditing} onDelete={remove}
            emptyMessage={books.length ? "Tidak ada buku yang cocok dengan pencarian." : "Rak masih kosong. Tambahkan buku pertamamu."} />
        </section>
      </div>
    </>
  );
}
