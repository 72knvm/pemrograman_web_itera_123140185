"""Jenis item yang dapat dimasukkan ke katalog perpustakaan."""

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Menyimpan identitas dan status pinjam yang dimiliki semua item."""

    def __init__(self, item_id, judul, tahun):
        """Simpan ID unik, judul, dan tahun terbit item."""
        self.__item_id = item_id
        self._judul = judul
        self._tahun = tahun
        self.__dipinjam = False

    @property
    def item_id(self):
        """Kembalikan ID item yang bersifat hanya-baca."""
        return self.__item_id

    @property
    def judul(self):
        """Kembalikan judul item."""
        return self._judul

    @property
    def is_dipinjam(self):
        """Kembalikan True jika item sedang dipinjam."""
        return self.__dipinjam

    def pinjam(self):
        """Ubah status jika tersedia dan kembalikan keberhasilannya."""
        if self.__dipinjam:
            return False
        self.__dipinjam = True
        return True

    def kembalikan(self):
        """Ubah status jika dipinjam dan kembalikan keberhasilannya."""
        if not self.__dipinjam:
            return False
        self.__dipinjam = False
        return True

    @abstractmethod
    def get_detail(self):
        """Kembalikan teks detail sesuai jenis item."""


class Book(LibraryItem):
    """Buku dengan nama penulis."""

    def __init__(self, item_id, judul, tahun, penulis):
        """Simpan data umum item dan nama penulis."""
        super().__init__(item_id, judul, tahun)
        self._penulis = penulis

    def get_detail(self):
        """Kembalikan judul, penulis, dan tahun terbit buku."""
        return f"Buku | {self.judul} — {self._penulis} ({self._tahun})"


class Magazine(LibraryItem):
    """Majalah dengan nomor edisi."""

    def __init__(self, item_id, judul, tahun, edisi):
        """Simpan data umum item dan nomor edisi."""
        super().__init__(item_id, judul, tahun)
        self._edisi = edisi

    def get_detail(self):
        """Kembalikan judul, edisi, dan tahun terbit majalah."""
        return f"Majalah | {self.judul} — edisi {self._edisi} ({self._tahun})"
