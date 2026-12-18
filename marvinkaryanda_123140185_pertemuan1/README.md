# Pertemuan 1 — Kasir Kantin

## Identitas

- Nama lengkap: Marvin Karyanda
- NIM: 123140185
- Kelas praktikum: RA

## Tentang aplikasi

Mini POS ini membantu kasir kantin mencatat barang yang dibeli dan menghitung pembayaran. Coba masukkan Buku Tulis seharga Rp12.500 sebanyak 4 buah, lalu isi uang bayar Rp50.000. Total awalnya Rp50.000, diskonnya Rp5.000, dan kembaliannya Rp5.000.

## Cara menjalankan

Buka folder ini di VS Code, lalu klik kanan `index.html` dan pilih **Open with Live Server**. Bisa juga jalankan `python -m http.server 8000` dari folder ini dan buka `http://localhost:8000`. Buka dari alamat yang sama kalau ingin melihat lagi keranjang yang tersimpan.

## Fitur

- [x] Nama minimal 3 karakter, harga minimal Rp500, dan jumlah berupa bilangan bulat minimal 1.
- [x] Pesan merah muncul di bawah isian yang salah. Form bersih lagi setelah barang berhasil masuk.
- [x] Tabel keranjang, subtotal per barang, total belanja, dan hapus barang.
- [x] Diskon otomatis 10% mulai Rp50.000.
- [x] Kembalian otomatis dan pesan jika uang bayar masih kurang.
- [x] Keranjang tetap ada setelah refresh. Tombol **Transaksi baru** menghapus data keranjang.

## Cara kerjanya

JavaScript memeriksa isian sebelum memasukkan barang ke array. Saat keranjang berubah, subtotal dihitung dari harga dikali jumlah, lalu tabel dan pembayaran ditampilkan ulang. Array diubah ke teks dengan `JSON.stringify()` sebelum disimpan ke `localStorage`. Saat halaman dibuka lagi, `JSON.parse()` mengembalikannya menjadi array.

Folder [modul](modul/) berisi latihan dasar sebelum masuk ke tugas kasir.

## Tangkapan layar

**Form dan keranjang kosong**

![Form utama Mini POS](screenshots/form.png)

**Pesan jika isian kurang lengkap**

![Validasi form barang](screenshots/validasi.png)

**Keranjang, diskon, dan kembalian**

![Tabel dan ringkasan pembayaran](screenshots/pembayaran.png)
