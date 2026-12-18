"""Model data matakuliah."""

from sqlalchemy import CheckConstraint, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from .meta import Base


class Matakuliah(Base):
    """Mewakili satu baris di tabel matakuliah."""

    __tablename__ = "matakuliah"

    __table_args__ = (
        CheckConstraint("sks > 0", name="ck_matakuliah_sks_positif"),
        CheckConstraint("semester > 0", name="ck_matakuliah_semester_positif"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    kode_mk: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    nama_mk: Mapped[str] = mapped_column(Text, nullable=False)
    sks: Mapped[int] = mapped_column(Integer, nullable=False)
    semester: Mapped[int] = mapped_column(Integer, nullable=False)

    def to_dict(self):
        """Kembalikan data kolom agar dapat dirender sebagai JSON."""
        return {
            "id": self.id,
            "kode_mk": self.kode_mk,
            "nama_mk": self.nama_mk,
            "sks": self.sks,
            "semester": self.semester,
        }
