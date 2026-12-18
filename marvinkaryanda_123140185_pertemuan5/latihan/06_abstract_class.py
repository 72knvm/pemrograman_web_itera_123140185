"""Definisikan kontrak method dengan abstract class."""

from abc import ABC, abstractmethod


class Bentuk(ABC):
    """Semua bentuk harus bisa menghitung luas."""

    @abstractmethod
    def luas(self):
        """Kembalikan luas bentuk."""


class Persegi(Bentuk):
    """Bentuk dengan empat sisi yang sama."""

    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        """Kembalikan hasil sisi dikali sisi."""
        return self.sisi ** 2


print(Persegi(5).luas())
