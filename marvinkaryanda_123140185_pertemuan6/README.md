# Pertemuan 6 — API Mahasiswa dan Mata Kuliah

## Identitas

- Nama lengkap: Marvin Karyanda
- NIM: 123140185
- Kelas praktikum: RA

## Tentang proyek

Saya memakai struktur `pyramid_mahasiswa` dari modul sebagai dasar. API ini bisa melihat daftar, membuka detail, menambah, mengubah, dan menghapus data mahasiswa serta mata kuliah. Saat menambah mata kuliah, kode dan nama harus diisi, sedangkan SKS dan semester harus berupa bilangan bulat positif.

## Cara menjalankan

Butuh Python 3.10+ dan PostgreSQL. Buat database kosong bernama `praktikum6`, lalu jalankan ini di PowerShell dari folder proyek.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
Copy-Item .env.example .env
```

Edit `DATABASE_URL` di `.env` sesuai akun PostgreSQL. Setelah itu, jalankan migrasi, isi data awal, dan nyalakan server.

```powershell
alembic upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db
pserve development.ini
```

Migrasi pertama membuat tabel mahasiswa. Migrasi berikutnya menambah tabel mata kuliah. Skrip data awal menambah tiga contoh mata kuliah dan dua mahasiswa. Data yang sudah ada dengan kode atau NIM yang sama dilewati kalau skrip dijalankan lagi.

## Rute yang dipakai

| Method | Mata kuliah | Mahasiswa | Hasil |
| --- | --- | --- | --- |
| GET | `/api/matakuliah` | `/api/mahasiswa` | Daftar data |
| GET | `/api/matakuliah/{id}` | `/api/mahasiswa/{id}` | Detail |
| POST | `/api/matakuliah` | `/api/mahasiswa` | Data baru |
| PUT | `/api/matakuliah/{id}` | `/api/mahasiswa/{id}` | Data yang sudah diubah |
| DELETE | `/api/matakuliah/{id}` | `/api/mahasiswa/{id}` | Konfirmasi hapus |

POST mengembalikan 201. Isian yang salah mengembalikan 400, ID yang tidak ada mengembalikan 404, dan kode atau NIM yang sudah dipakai mengembalikan 409.

Untuk Mahasiswa, isi `nim`, `nama`, dan `jurusan`. Alamat dan tanggal lahir boleh dikosongkan. Tanggal lahir pakai format `YYYY-MM-DD`.

```powershell
curl.exe -i http://localhost:6543/api/matakuliah
'{"kode_mk":"IF2201","nama_mk":"Pemrograman Lanjut","sks":3,"semester":4}' |
  curl.exe -i -H "Content-Type: application/json" --data-binary "@-" http://localhost:6543/api/matakuliah
```

Pakai ID dari respons POST untuk mengetes detail, PUT, dan DELETE.

## Hasil pengujian cURL

Gambar di bawah menampilkan respons dari pengujian langsung ke server Pyramid yang terhubung ke PostgreSQL.

![CRUD mata kuliah dan respons validasi](screenshots/matakuliah.png)

![CRUD mahasiswa](screenshots/mahasiswa.png)
