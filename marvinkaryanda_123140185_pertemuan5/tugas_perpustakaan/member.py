"""Peminjaman item atas nama anggota perpustakaan."""


class Member:
    """Mencatat item yang sedang dipinjam oleh satu anggota."""

    def __init__(self, nama):
        """Simpan nama anggota dan siapkan catatan pinjam kosong."""
        self.nama = nama
        self.__pinjaman = {}

    def pinjam(self, item):
        """Pinjam item jika tersedia, lalu simpan ke catatan anggota."""
        if not item.pinjam():
            return False
        self.__pinjaman[item.item_id] = item
        return True

    def kembalikan(self, item_id):
        """Kembalikan item yang dipinjam anggota ini berdasarkan ID."""
        item = self.__pinjaman.get(item_id)
        if item is None or not item.kembalikan():
            return False
        del self.__pinjaman[item_id]
        return True
