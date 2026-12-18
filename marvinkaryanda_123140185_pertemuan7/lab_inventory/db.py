"""Konfigurasi koneksi dan pembuatan sesi SQLAlchemy."""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker


def database_url(settings=None):
    """Ambil URL dari konfigurasi pengujian atau DATABASE_URL di .env."""
    load_dotenv()
    settings = settings or {}
    url = settings.get("sqlalchemy.url") or os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError("Isi DATABASE_URL di .env sebelum menjalankan aplikasi.")
    return url


def make_session_factory(url):
    """Buat pengelola sesi dengan koneksi yang diperiksa sebelum dipakai."""
    engine = create_engine(url, pool_pre_ping=True)
    if engine.dialect.name == "sqlite":
        # Database tes juga harus menegakkan foreign key.
        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            cursor = connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()
    return sessionmaker(bind=engine)
