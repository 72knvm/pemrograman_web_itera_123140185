# Pertemuan 3 — Rak Buku Pribadi

## Identitas

- Nama lengkap: Marvin Karyanda
- NIM: 123140185
- Kelas praktikum: RA

## Tentang aplikasi

Rak Buku Pribadi buat mencatat buku yang sudah dimiliki, sedang dibaca, atau ingin dibeli. Buku bisa ditambah, diedit, dihapus, dan dicari dari judul atau nama penulis. Ada filter per status dan halaman statistik buat melihat jumlah buku di tiap status.

## Cara menjalankan

Butuh Node.js 20.19+ atau 22.12+.

```bash
npm install
npm run dev
```

Buka alamat yang muncul di terminal. Untuk cek hasil build, jalankan `npm run build`.

## Bagian React yang dipakai

- `BookForm`, `BookFilter`, dan `BookList` dipisah supaya masing-masing punya tugas yang jelas. Props-nya dicek dengan PropTypes.
- `useState` menyimpan isian form, data koleksi, dan pilihan pencarian. `useEffect` menyimpan koleksi ke browser setiap kali ada perubahan.
- `BookContext` menghubungkan halaman koleksi dan statistik ke data yang sama. React Router mengatur perpindahan kedua halaman.
- `useLocalStorage` memuat dan menyimpan koleksi. `useBookStats` menghitung jumlah buku dari data itu.

## Tangkapan layar

![Halaman koleksi buku](screenshots/koleksi.png)

![Halaman statistik](screenshots/statistik.png)

## Hasil pengujian

Jalankan `npm test`. Tesnya mencakup validasi form, tambah, edit, hapus, pemulihan data, filter dan pencarian, serta statistik lewat navigasi.

Gambar ini diambil dari hasil Vitest yang dijalankan pada proyek.

![Hasil Vitest di terminal](screenshots/tes.png)
