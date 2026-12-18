"""Turunkan atribut umum ke class yang lebih spesifik."""


class Media:
    """Objek dengan judul."""

    def __init__(self, judul):
        self.judul = judul


class Audio(Media):
    """Media suara yang memiliki durasi dalam menit."""

    def __init__(self, judul, durasi):
        super().__init__(judul)
        self.durasi = durasi


rekaman = Audio("Diskusi Buku", 15)
print(rekaman.judul, rekaman.durasi)
