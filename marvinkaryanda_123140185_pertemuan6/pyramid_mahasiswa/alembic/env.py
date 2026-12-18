"""Jalankan migrasi Alembic memakai konfigurasi database aplikasi."""

from alembic import context
from sqlalchemy import create_engine, pool

from pyramid_mahasiswa.db import database_url
from pyramid_mahasiswa.models import Base


def run_migrations_offline():
    """Hasilkan SQL migrasi tanpa membuka koneksi."""
    context.configure(
        url=database_url(),
        target_metadata=Base.metadata,
        literal_binds=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Terapkan migrasi langsung ke database."""
    engine = create_engine(database_url(), poolclass=pool.NullPool)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=Base.metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
