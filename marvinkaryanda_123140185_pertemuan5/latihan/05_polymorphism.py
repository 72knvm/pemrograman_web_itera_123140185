"""Panggil method yang sama dari dua jenis objek."""


class Kartu:
    """Media fisik yang punya deskripsi singkat."""

    def detail(self):
        """Kembalikan jenis media."""
        return "Kartu cetak"


class Berkas:
    """Media digital yang punya deskripsi singkat."""

    def detail(self):
        """Kembalikan jenis media."""
        return "Berkas digital"


for media in (Kartu(), Berkas()):
    print(media.detail())
