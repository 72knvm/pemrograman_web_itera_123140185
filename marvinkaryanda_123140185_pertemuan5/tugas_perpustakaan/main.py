"""Contoh penambahan, pencarian, dan peminjaman koleksi."""

from library import Library
from library_item import Book, Magazine
from member import Member


def tampilkan_item(daftar):
    """Cetak detail polimorfis dan status untuk setiap item."""
    if not daftar:
        print("  Tidak ada item yang cocok.")
    for item in daftar:
        status = "Dipinjam" if item.is_dipinjam else "Tersedia"
        print(f"  {item.item_id} | {item.get_detail()} | {status}")


def main():
    """Demonstrasikan katalog, pencarian, peminjaman, dan pengembalian."""
    print("Perpustakaan Kampus")
    perpustakaan = Library()
    buku = Book("B001", "Laskar Pelangi", 2005, "Andrea Hirata")
    koleksi_awal = [
        buku,
        Book("B002", "Filosofi Teras", 2018, "Henry Manampiring"),
        Magazine("M001", "Sains Kampus", 2026, 12),
        Magazine("M002", "Literasi", 2026, 5),
    ]
    for item in koleksi_awal:
        perpustakaan.tambah_item(item)
        print(f"+ {item.item_id}: {item.judul} ditambahkan")

    print("\nKatalog tersedia")
    tampilkan_item(perpustakaan.daftar_tersedia())
    print("\nCari judul 'sains'")
    tampilkan_item(perpustakaan.cari("sains"))

    anggota = Member("Nadia")
    if anggota.pinjam(buku):
        print(f"\n{anggota.nama} meminjam {buku.judul}.")
    print("Cari ID 'b001'")
    tampilkan_item(perpustakaan.cari("b001"))
    print("\nKatalog tersedia setelah peminjaman")
    tampilkan_item(perpustakaan.daftar_tersedia())

    if anggota.kembalikan(buku.item_id):
        print(f"\n{anggota.nama} mengembalikan {buku.judul}.")
    tampilkan_item(perpustakaan.cari(buku.item_id))


if __name__ == "__main__":
    main()
