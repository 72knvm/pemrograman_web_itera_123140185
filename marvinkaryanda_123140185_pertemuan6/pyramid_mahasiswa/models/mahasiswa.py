"""Model data mahasiswa."""

from datetime import date

from sqlalchemy import Date, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from .meta import Base


class Mahasiswa(Base):
    """Mewakili satu baris di tabel mahasiswa."""

    __tablename__ = "mahasiswa"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nim: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    nama: Mapped[str] = mapped_column(Text, nullable=False)
    jurusan: Mapped[str] = mapped_column(Text, nullable=False)
    tanggal_lahir: Mapped[date | None] = mapped_column(Date)
    alamat: Mapped[str | None] = mapped_column(Text)

    def to_dict(self):
        """Kembalikan data kolom agar dapat dirender sebagai JSON."""
        return {
            "id": self.id,
            "nim": self.nim,
            "nama": self.nama,
            "jurusan": self.jurusan,
            "tanggal_lahir": (
                self.tanggal_lahir.isoformat() if self.tanggal_lahir else None
            ),
            "alamat": self.alamat,
        }
