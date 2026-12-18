"""Daftarkan kedua model inventaris pada metadata Alembic."""

from .inventory import Category, Equipment
from .meta import Base

__all__ = ["Base", "Category", "Equipment"]
