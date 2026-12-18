"""Bandingkan pengelolaan status dengan dictionary dan class."""


def pinjam(data):
    """Ubah status koleksi procedural menjadi dipinjam."""
    data["dipinjam"] = True


class Koleksi:
    """Simpan status pinjam di dalam objek."""

    def __init__(self):
        self.dipinjam = False

    def pinjam(self):
        """Ubah status objek menjadi dipinjam."""
        self.dipinjam = True


data_buku = {"dipinjam": False}
buku = Koleksi()
pinjam(data_buku)
buku.pinjam()
print(data_buku["dipinjam"], buku.dipinjam)
