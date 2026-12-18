# Pertemuan 2 — Ruang Kuliah

## Identitas

- Nama lengkap: Marvin Karyanda
- NIM: 123140185
- Kelas praktikum: RA

## Tentang aplikasi

Ruang Kuliah dipakai buat mencatat tugas dari beberapa mata kuliah. Setiap tugas punya judul, mata kuliah, dan tenggat. Tugas aktif diurutkan dari tenggat terdekat. Tugas yang sudah selesai pindah ke bagian bawah daftar dan bisa dibuka lagi kalau masih perlu dikerjakan.

Data disimpan di browser, jadi tetap ada setelah halaman di-refresh. Di bagian atas ada cuaca kampus ITERA dari Open-Meteo. Kalau koneksi cuaca bermasalah, daftar tugas tetap bisa dipakai.

## Cara menjalankan

Buka `index.html` dengan Live Server dari VS Code. Bisa juga jalankan `python -m http.server 8000` di folder ini lalu buka `http://localhost:8000`. Koneksi internet dipakai untuk mengambil data cuaca.

## Fitur ES6+ di kode

- const untuk data tetap, let untuk penghitung yang berubah. [Baris 3](script.js#L3), [Baris 155](script.js#L155).
- Arrow function untuk escape, tanggal, urutan, dan deskripsi cuaca. [Baris 6](script.js#L6), [Baris 13](script.js#L13).
- Template literal untuk membuat daftar tugas. [Baris 159](script.js#L159).
- async/await untuk mengambil cuaca dari API. [Baris 179](script.js#L179), [Baris 185](script.js#L185).
- Class untuk data tugas dan pengelola dashboard. [Baris 23](script.js#L23), [Baris 33](script.js#L33).
- Destructuring dan spread untuk membaca dan memperbarui tugas. [Baris 87](script.js#L87), [Baris 100](script.js#L100).
- localStorage untuk membaca dan menyimpan tugas. [Baris 60](script.js#L60), [Baris 77](script.js#L77).

## Tangkapan layar

Tampilan ini memakai data cuaca Open-Meteo yang direkam saat pengujian.

![Dashboard dengan daftar tugas dan ringkasan cuaca](screenshots/dashboard.png)
