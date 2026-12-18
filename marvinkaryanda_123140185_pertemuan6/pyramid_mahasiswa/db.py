"""Konfigurasi koneksi dan pembuatan sesi SQLAlchemy."""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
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
    return sessionmaker(bind=create_engine(url, pool_pre_ping=True))
