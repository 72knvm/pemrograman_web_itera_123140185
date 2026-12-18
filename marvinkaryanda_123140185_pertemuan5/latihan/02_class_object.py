"""Buat dua objek independen dari satu class."""


class Rak:
    """Satu rak dengan label dan daftar judul sendiri."""

    def __init__(self, label):
        self.label = label
        self.judul = []

    def tambah(self, judul):
        """Masukkan satu judul ke rak."""
        self.judul.append(judul)


rak_a = Rak("A")
rak_b = Rak("B")
rak_a.tambah("Dasar Python")
print(rak_a.label, rak_a.judul)
print(rak_b.label, rak_b.judul)
