"""Registrasi semua model sebelum migrasi atau penggunaan ORM."""

from .mahasiswa import Mahasiswa
from .matakuliah import Matakuliah
from .meta import Base

__all__ = ["Base", "Mahasiswa", "Matakuliah"]
