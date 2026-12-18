# Pertemuan 5 — Perpustakaan Kampus

## Identitas

- Nama lengkap: Marvin Karyanda
- NIM: 123140185
- Kelas praktikum: RA

## Tentang program

Program ini menyimpan contoh buku dan majalah. Saat dijalankan, program menambahkan koleksi, menampilkan barang yang tersedia, lalu mencari item berdasarkan potongan judul dan ID. Ada juga contoh anggota meminjam dan mengembalikan buku supaya kelihatan kapan buku masuk lagi ke daftar tersedia.

## OOP yang dipakai

- **Class.** Saya memakai `Library` untuk katalog dan `Member` untuk mencatat pinjaman seorang anggota.
- **Inheritance.** `Book` dan `Magazine` mewarisi judul, ID, dan status pinjam dari `LibraryItem`.
- **Encapsulation.** Koleksi dan status pinjam disimpan di atribut privat. Statusnya bisa dibaca lewat property dan diubah lewat method pinjam atau kembalikan.
- **Polymorphism.** Katalog cukup memanggil `get_detail()`. Buku menampilkan penulisnya, sedangkan majalah menampilkan nomor edisinya.

## Cara menjalankan

```bash
cd tugas_perpustakaan
python main.py
```

Folder `latihan/` berisi contoh kecil untuk tiap materi OOP. Setiap skrip bisa dijalankan sendiri dengan Python 3.

## Hasil di terminal

![Katalog, hasil pencarian, dan demo peminjaman](screenshots/perpustakaan.png)
