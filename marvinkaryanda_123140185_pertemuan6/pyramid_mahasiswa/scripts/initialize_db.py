"""Isi contoh mahasiswa dan matakuliah setelah migrasi."""

from sqlalchemy.dialects.postgresql import insert

from ..db import database_url, make_session_factory
from ..models import Mahasiswa, Matakuliah

MATAKULIAH_AWAL = [
    {"kode_mk": "IF2110", "nama_mk": "Pemrograman Web", "sks": 3, "semester": 3},
    {"kode_mk": "IF3140", "nama_mk": "Basis Data", "sks": 4, "semester": 5},
    {"kode_mk": "IF2130", "nama_mk": "Algoritma", "sks": 3, "semester": 3},
]
MAHASISWA_AWAL = [
    {"nim": "123140201", "nama": "Nadia Putri", "jurusan": "Informatika"},
    {"nim": "123140202", "nama": "Raka Pratama", "jurusan": "Informatika"},
]


def main():
    """Masukkan data yang belum ada dan laporkan hasilnya."""
    sessions = make_session_factory(database_url())
    with sessions.begin() as session:
        for model, unique_field, data in (
            (Mahasiswa, "nim", MAHASISWA_AWAL),
            (Matakuliah, "kode_mk", MATAKULIAH_AWAL),
        ):
            statement = insert(model).values(data)
            session.execute(
                statement.on_conflict_do_nothing(index_elements=[unique_field])
            )
    print("Data awal mahasiswa dan mata kuliah siap dipakai.")


if __name__ == "__main__":
    main()
