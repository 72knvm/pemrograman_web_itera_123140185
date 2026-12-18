"""Kategori dan alat laboratorium dengan relasi satu ke banyak."""

from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .meta import Base


class Category(Base):
    """Kelompok alat seperti ukur, optik, atau jaringan."""

    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)
    description: Mapped[str] = mapped_column(String(240), default="")
    equipment: Mapped[list["Equipment"]] = relationship(
        back_populates="category", passive_deletes="all"
    )


class Equipment(Base):
    """Alat dengan kode inventaris yang unik dan satu kategori."""

    __tablename__ = "equipment"
    __table_args__ = (
        CheckConstraint("quantity >= 0", name="ck_equipment_quantity"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(30), unique=True)
    name: Mapped[str] = mapped_column(String(120))
    quantity: Mapped[int]
    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id", ondelete="RESTRICT"), index=True
    )
    category: Mapped[Category] = relationship(back_populates="equipment")
