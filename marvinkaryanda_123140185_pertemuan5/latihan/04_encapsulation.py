"""Kelola atribut privat melalui property dan method."""


class Kuota:
    """Jaga kuota agar tidak turun di bawah nol."""

    def __init__(self, sisa):
        self.__sisa = sisa

    @property
    def sisa(self):
        """Baca sisa kuota."""
        return self.__sisa

    def pakai(self):
        """Kurangi kuota jika masih tersedia."""
        if self.__sisa > 0:
            self.__sisa -= 1


kuota = Kuota(1)
kuota.pakai()
kuota.pakai()
print(kuota.sisa)
