# Pertemuan 7 — Inventaris Lab

## Identitas

- Nama lengkap: Marvin Karyanda
- NIM: 123140185
- Kelas praktikum: RA

## Tentang aplikasi

API ini mencatat alat laboratorium, jumlah unit, dan kategorinya. Contohnya, multimeter dan osiloskop bisa masuk kategori **Elektronika**. Satu kategori bisa punya banyak alat, sedangkan satu alat punya satu kategori. Penghubungnya adalah `category_id` di tabel alat.

Kode alat dibuat unik. Jumlah alat boleh nol. Kategori yang masih dipakai alat baru bisa dihapus setelah alatnya dipindah atau dihapus.

## Cara menjalankan

Butuh Python 3.10+ dan PostgreSQL. Siapkan database kosong bernama `praktikum7`. Dari folder ini, jalankan perintah berikut di PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
Copy-Item .env.example .env
```

Buka `.env`, lalu sesuaikan `DATABASE_URL` dengan akun dan port PostgreSQL yang dipakai. Jalankan migrasi dan server.

```powershell
alembic upgrade head
pserve development.ini
```

Alamat API ada di `http://localhost:6544`.

## Coba API

| Method | Kategori | Alat |
| --- | --- | --- |
| GET | `/api/categories` | `/api/equipment` |
| GET | `/api/categories/{id}` | `/api/equipment/{id}` |
| POST | `/api/categories` | `/api/equipment` |
| PUT | `/api/categories/{id}` | `/api/equipment/{id}` |
| DELETE | `/api/categories/{id}` | `/api/equipment/{id}` |

Buat kategori dulu dengan body seperti `{"name":"Elektronika","description":"Alat ukur lab"}`. Pakai ID kategori dari respons saat membuat alat. Misalnya, jika ID-nya 1, kirim `{"code":"EL-01","name":"Multimeter","quantity":3,"category_id":1}`.

Marshmallow memeriksa data masuk dan menyusun respons JSON. View menangani request dan status HTTP. Aturan seperti pengecekan kategori dan larangan menghapus kategori yang masih dipakai ada di service.

## Menjalankan tes

```powershell
python -m pytest -q
```

Tes menyiapkan database SQLite sementara lewat Alembic. Data pengujian mencakup CRUD di kedua endpoint, hubungan alat ke kategori, kode duplikat, isian yang salah, dan aturan hapus kategori.

![Hasil pytest](screenshots/tes.png)
