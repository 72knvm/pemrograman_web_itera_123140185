"""CRUD matakuliah melalui URL Dispatch Pyramid."""

from pyramid.view import view_config

from ..models import Matakuliah
from .crud import CrudViews


@view_config(route_name="matakuliah_list", renderer="json", attr="index")
@view_config(route_name="matakuliah_detail", renderer="json", attr="detail")
@view_config(route_name="matakuliah_create", renderer="json", attr="create")
@view_config(route_name="matakuliah_update", renderer="json", attr="update")
@view_config(route_name="matakuliah_delete", renderer="json", attr="delete")
class MatakuliahViews(CrudViews):
    """Gunakan aturan isian matakuliah untuk operasi CRUD."""

    model = Matakuliah
    unique_field = "kode_mk"
    text_fields = ("kode_mk", "nama_mk")
    integer_fields = ("sks", "semester")
