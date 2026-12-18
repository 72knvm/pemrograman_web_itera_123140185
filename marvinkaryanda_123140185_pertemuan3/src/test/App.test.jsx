import { fireEvent, render, screen, within } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { describe, expect, it } from "vitest";
import App from "../App";
import { BookProvider, BOOK_STORAGE_KEY } from "../context/BookContext";

const savedBooks = [
  { id: "1", title: "Laut Bercerita", author: "Leila S. Chudori", status: "milik" },
  { id: "2", title: "Filosofi Teras", author: "Henry Manampiring", status: "baca" },
  { id: "3", title: "Bumi Manusia", author: "Pramoedya Ananta Toer", status: "beli" },
];

function renderApp(books) {
  if (books) localStorage.setItem(BOOK_STORAGE_KEY, JSON.stringify(books));
  return render(
    <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <BookProvider><App /></BookProvider>
    </MemoryRouter>,
  );
}

function fill(label, value) {
  fireEvent.change(screen.getByLabelText(label), { target: { value } });
}

describe("Rak Buku Pribadi", () => {
  it("menolak form kosong dan menunjukkan kedua pesan", () => {
    renderApp();
    fireEvent.click(screen.getByRole("button", { name: "Tambah buku" }));
    expect(screen.getByText("Judul buku wajib diisi.")).toBeVisible();
    expect(screen.getByText("Nama penulis wajib diisi.")).toBeVisible();
    expect(screen.getByText(/rak masih kosong/i)).toBeVisible();
  });

  it("menambah buku dan menyimpan data ke localStorage", () => {
    renderApp();
    fill("Judul buku", "  Aroma Karsa  ");
    fill("Penulis", "Dewi Lestari");
    fill(/^Status$/, "baca");
    fireEvent.click(screen.getByRole("button", { name: "Tambah buku" }));
    expect(screen.getByRole("heading", { name: "Aroma Karsa" })).toBeVisible();
    expect(JSON.parse(localStorage.getItem(BOOK_STORAGE_KEY))).toEqual([
      expect.objectContaining({ title: "Aroma Karsa", author: "Dewi Lestari", status: "baca" }),
    ]);
  });

  it("memuat koleksi yang sudah tersimpan", () => {
    renderApp(savedBooks);
    expect(screen.getByRole("heading", { name: "Laut Bercerita" })).toBeVisible();
    expect(screen.getByRole("heading", { name: "Bumi Manusia" })).toBeVisible();
  });

  it("mengedit judul dan status buku", () => {
    renderApp(savedBooks);
    fireEvent.click(screen.getByRole("button", { name: "Edit Laut Bercerita" }));
    fill("Judul buku", "Laut Bercerita Edisi Baru");
    fill(/^Status$/, "baca");
    fireEvent.click(screen.getByRole("button", { name: "Simpan perubahan" }));
    const book = screen.getByRole("heading", { name: "Laut Bercerita Edisi Baru" }).closest("li");
    expect(within(book).getByText("Sedang dibaca")).toBeVisible();
  });

  it("menghapus buku dari daftar dan penyimpanan", () => {
    renderApp(savedBooks);
    fireEvent.click(screen.getByRole("button", { name: "Hapus Filosofi Teras" }));
    expect(screen.queryByRole("heading", { name: "Filosofi Teras" })).not.toBeInTheDocument();
    expect(JSON.parse(localStorage.getItem(BOOK_STORAGE_KEY))).toHaveLength(2);
  });

  it("mencari judul atau penulis sekaligus memfilter status", () => {
    renderApp(savedBooks);
    fill("Cari buku", "leila");
    expect(screen.getByRole("heading", { name: "Laut Bercerita" })).toBeVisible();
    expect(screen.queryByRole("heading", { name: "Bumi Manusia" })).not.toBeInTheDocument();
    fill("Cari buku", "BUMI");
    expect(screen.getByRole("heading", { name: "Bumi Manusia" })).toBeVisible();
    fill("Filter status", "milik");
    expect(screen.getByText(/tidak ada buku yang cocok/i)).toBeVisible();
  });

  it("menampilkan statistik dari koleksi yang sama setelah navigasi", async () => {
    renderApp(savedBooks);
    fireEvent.click(screen.getByRole("link", { name: "Statistik" }));
    expect(await screen.findByRole("heading", { name: "Statistik rak" })).toBeVisible();
    expect(screen.getByRole("heading", { name: "3 buku dalam koleksi" })).toBeVisible();
    expect(screen.getByRole("meter", { name: "Sedang dibaca" })).toHaveAttribute("value", "1");
  });
});
