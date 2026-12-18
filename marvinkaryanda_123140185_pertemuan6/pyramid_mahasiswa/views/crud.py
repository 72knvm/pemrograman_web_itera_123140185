"""Alur HTTP CRUD yang dipakai bersama oleh kedua model kampus."""

from pyramid.httpexceptions import HTTPBadRequest, HTTPConflict, HTTPNotFound
from pyramid.view import view_config
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError


@view_config(context=HTTPBadRequest, renderer="json")
@view_config(context=HTTPNotFound, renderer="json")
@view_config(context=HTTPConflict, renderer="json")
def data_error(error, request):
    """Kembalikan pesan kesalahan sebagai JSON dengan status HTTP aslinya."""
    request.response.status_int = error.status_int
    return {"error": error.detail or error.title}


class CrudViews:
    """Kelola transaksi dan validasi yang sama untuk dua tabel."""

    integer_fields = ()

    def __init__(self, request):
        self.request = request
        self.sessions = request.registry.session_factory

    def _find(self, session):
        """Cari model berdasarkan ID rute atau kirim 404."""
        try:
            item_id = int(self.request.matchdict["id"])
        except ValueError as error:
            raise HTTPNotFound("Data tidak ditemukan.") from error
        if item_id <= 0 or item_id > 2_147_483_647:
            raise HTTPNotFound("Data tidak ditemukan.")
        item = session.get(self.model, item_id)
        if item is None:
            raise HTTPNotFound("Data tidak ditemukan.")
        return item

    def _payload(self):
        """Baca objek JSON dan validasi semua kolom yang diperlukan."""
        try:
            data = self.request.json_body
        except (ValueError, UnicodeError) as error:
            raise HTTPBadRequest("Body harus berupa JSON yang valid.") from error
        if not isinstance(data, dict):
            raise HTTPBadRequest("Body harus berupa objek JSON.")

        values = {}
        for name in self.text_fields:
            raw_value = data.get(name)
            if (not isinstance(raw_value, str) or not raw_value.strip()
                    or "\x00" in raw_value):
                raise HTTPBadRequest(f"{name} wajib diisi dengan teks yang valid.")
            values[name] = raw_value.strip()
        for name in self.integer_fields:
            raw_value = data.get(name)
            if type(raw_value) is not int or not 1 <= raw_value <= 2_147_483_647:
                raise HTTPBadRequest(f"{name} wajib berupa bilangan bulat positif.")
            values[name] = raw_value
        return self._extra_fields(data, values)

    def _extra_fields(self, data, values):
        """Lengkapi kolom khusus bila model memiliki isian opsional."""
        return values

    def index(self):
        """Tampilkan seluruh data berdasarkan urutan ID."""
        with self.sessions() as session:
            rows = session.scalars(select(self.model).order_by(self.model.id))
            return [item.to_dict() for item in rows]

    def detail(self):
        """Tampilkan satu data berdasarkan ID."""
        with self.sessions() as session:
            return self._find(session).to_dict()

    def create(self):
        """Tambahkan satu data baru dan kembalikan status 201."""
        values = self._payload()
        try:
            with self.sessions.begin() as session:
                item = self.model(**values)
                session.add(item)
                session.flush()
                result = item.to_dict()
        except IntegrityError as error:
            raise HTTPConflict(f"{self.unique_field} sudah digunakan.") from error

        self.request.response.status_int = 201
        return result

    def update(self):
        """Ganti isian data yang cocok dengan ID pada URL."""
        try:
            with self.sessions.begin() as session:
                item = self._find(session)
                for name, value in self._payload().items():
                    setattr(item, name, value)
                result = item.to_dict()
        except IntegrityError as error:
            raise HTTPConflict(f"{self.unique_field} sudah digunakan.") from error
        return result

    def delete(self):
        """Hapus data dan kembalikan ID yang telah dihapus."""
        with self.sessions.begin() as session:
            item = self._find(session)
            result = {"id": item.id, "message": "Data dihapus."}
            session.delete(item)
        return result
