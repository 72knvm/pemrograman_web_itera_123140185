"""Informasi singkat saat membuka alamat utama API."""

from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home(request):
    """Kembalikan daftar alamat koleksi."""
    return {"api": "Kampus", "endpoints": ["/api/mahasiswa", "/api/matakuliah"]}
