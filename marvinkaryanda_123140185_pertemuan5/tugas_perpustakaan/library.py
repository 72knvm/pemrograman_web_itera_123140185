"""Pengelolaan koleksi perpustakaan."""

from library_item import LibraryItem


class Library:
    """Mengelola item yang bisa dicari dan ditampilkan di katalog."""

    def __init__(self):
        """Buat koleksi kosong yang diindeks berdasarkan ID."""
        self.__koleksi = {}

    def tambah_item(self, item):
        """Simpan item baru dan tolak ID yang sudah terdaftar."""
        if not isinstance(item, LibraryItem):
            raise TypeError("Koleksi hanya menerima LibraryItem.")
        kode = item.item_id.casefold()
        if kode in self.__koleksi:
            raise ValueError(f"ID {item.item_id} sudah terdaftar.")
        self.__koleksi[kode] = item

    def daftar_tersedia(self):
        """Kembalikan item yang masih bisa dipinjam."""
        return [item for item in self.__koleksi.values() if not item.is_dipinjam]

    def cari(self, kata_kunci):
        """Kembalikan item dengan ID cocok atau judul berisi kata kunci."""
        kata_kunci = kata_kunci.strip().casefold()
        if not kata_kunci:
            return []
        return [
            item for item in self.__koleksi.values()
            if kata_kunci == item.item_id.casefold()
            or kata_kunci in item.judul.casefold()
        ]
