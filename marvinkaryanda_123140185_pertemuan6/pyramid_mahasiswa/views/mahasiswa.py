"""CRUD mahasiswa melalui URL Dispatch Pyramid."""

from datetime import date

from pyramid.httpexceptions import HTTPBadRequest
from pyramid.view import view_config

from ..models import Mahasiswa
from .crud import CrudViews


@view_config(route_name="mahasiswa_list", renderer="json", attr="index")
@view_config(route_name="mahasiswa_detail", renderer="json", attr="detail")
@view_config(route_name="mahasiswa_create", renderer="json", attr="create")
@view_config(route_name="mahasiswa_update", renderer="json", attr="update")
@view_config(route_name="mahasiswa_delete", renderer="json", attr="delete")
class MahasiswaViews(CrudViews):
    """Gunakan aturan isian mahasiswa untuk operasi CRUD."""

    model = Mahasiswa
    unique_field = "nim"
    text_fields = ("nim", "nama", "jurusan")

    def _extra_fields(self, data, values):
        """Periksa alamat opsional dan baca tanggal lahir bila diberikan."""
        alamat = data.get("alamat")
        if alamat is not None and (not isinstance(alamat, str) or "\x00" in alamat):
            raise HTTPBadRequest("alamat harus berupa teks.")
        values["alamat"] = alamat.strip() if alamat else None

        tanggal_lahir = data.get("tanggal_lahir")
        try:
            values["tanggal_lahir"] = (
                date.fromisoformat(tanggal_lahir)
                if tanggal_lahir is not None and tanggal_lahir != ""
                else None
            )
            if tanggal_lahir and values["tanggal_lahir"].isoformat() != tanggal_lahir:
                raise ValueError("Format tanggal harus YYYY-MM-DD.")
        except (TypeError, ValueError) as error:
            raise HTTPBadRequest("Gunakan format tanggal YYYY-MM-DD.") from error
        return values
