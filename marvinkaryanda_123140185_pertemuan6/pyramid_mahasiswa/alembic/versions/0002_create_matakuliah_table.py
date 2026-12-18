"""Create matakuliah table.

Revisi dihasilkan dari metadata model dengan Alembic autogenerate.
Revision ID: 0002_matakuliah
Revises: 0001_mahasiswa
"""

from alembic import op
import sqlalchemy as sa

revision = "0002_matakuliah"
down_revision = "0001_mahasiswa"
branch_labels = None
depends_on = None


def upgrade():
    """Siapkan tabel Matakuliah dan batas nilai positif."""
    op.create_table(
        "matakuliah",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("kode_mk", sa.Text(), nullable=False),
        sa.Column("nama_mk", sa.Text(), nullable=False),
        sa.Column("sks", sa.Integer(), nullable=False),
        sa.Column("semester", sa.Integer(), nullable=False),
        sa.CheckConstraint("semester > 0", name="ck_matakuliah_semester_positif"),
        sa.CheckConstraint("sks > 0", name="ck_matakuliah_sks_positif"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("kode_mk"),
    )


def downgrade():
    """Hapus tabel Matakuliah dan pertahankan tabel Mahasiswa."""
    op.drop_table("matakuliah")
