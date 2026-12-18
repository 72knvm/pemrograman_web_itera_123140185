"""Aturan bisnis inventaris tanpa ketergantungan pada HTTP."""

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import joinedload

from .models import Category, Equipment


class RecordNotFound(Exception):
    """Data dengan ID tersebut tidak ditemukan."""


class BusinessConflict(Exception):
    """Operasi bertentangan dengan data yang sudah ada."""


class InvalidCategory(Exception):
    """Alat merujuk ke kategori yang tidak ada."""


class InventoryService:
    """Menangani operasi umum koleksi dalam sesi yang diberikan view."""

    def __init__(self, session):
        self.session = session

    def query(self):
        """Buat kueri dasar untuk satu jenis model."""
        return select(self.model)

    def all(self):
        """Baca semua data menurut ID."""
        return self.session.scalars(self.query().order_by(self.model.id)).all()

    def get(self, item_id):
        """Baca satu data atau laporkan ID yang tidak ada."""
        statement = self.query().where(self.model.id == item_id)
        item = self.session.scalars(statement).one_or_none()
        if item is None:
            raise RecordNotFound("Data tidak ditemukan.")
        return item

    def create(self, values):
        """Simpan data baru melalui implementasi update model."""
        item = self.model()
        self.session.add(item)
        return self.update(item, values)

    def update(self, item, values):
        """Ubah dan validasi data terhadap constraint pada database."""
        for name, value in values.items():
            setattr(item, name, value)
        try:
            self.session.flush()
        except IntegrityError as error:
            raise BusinessConflict(self.conflict_message) from error
        return item

    def delete(self, item):
        """Hapus data. Kegagalan constraint diterjemahkan oleh subclass."""
        self.session.delete(item)
        self.session.flush()


class CategoryService(InventoryService):
    """Kelola kategori serta cegah penghapusan kategori yang masih dipakai."""

    model = Category
    conflict_message = "Nama kategori sudah digunakan."

    def delete(self, item):
        """Tolak penghapusan saat masih ada alat yang memakai kategori."""
        try:
            super().delete(item)
        except IntegrityError as error:
            raise BusinessConflict("Kategori masih dipakai oleh alat.") from error


class EquipmentService(InventoryService):
    """Kelola alat dan pastikan kategori alat benar-benar ada."""

    model = Equipment
    conflict_message = "Kode alat sudah digunakan atau kategorinya berubah."

    def query(self):
        """Muat kategori bersamaan agar daftar alat cukup satu kueri."""
        return select(Equipment).options(joinedload(Equipment.category))

    def update(self, item, values):
        """Periksa kategori sebelum menambah atau memindahkan alat."""
        with self.session.no_autoflush:
            category = self.session.get(Category, values["category_id"])
        if category is None:
            raise InvalidCategory("Kategori tujuan tidak ditemukan.")
        item.category = category
        return super().update(item, values)
