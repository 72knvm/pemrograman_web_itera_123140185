"""Terjemahkan request HTTP menjadi aksi service dan respons JSON."""

from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest
from pyramid.view import view_config

from ..schemas import CategorySchema, EquipmentSchema, ItemIdSchema
from ..services import (
    BusinessConflict,
    CategoryService,
    EquipmentService,
    InvalidCategory,
    RecordNotFound,
)


@view_config(route_name="home", renderer="json")
def home(request):
    """Tampilkan pintu masuk ke API inventaris."""
    return {"api": "Inventaris Lab", "endpoints": ["/api/categories", "/api/equipment"]}


@view_config(context=HTTPBadRequest, renderer="json")
@view_config(context=ValidationError, renderer="json")
@view_config(context=InvalidCategory, renderer="json")
@view_config(context=RecordNotFound, renderer="json")
@view_config(context=BusinessConflict, renderer="json")
def api_error(error, request):
    """Ubah error dari parser, schema, dan service menjadi JSON."""
    if isinstance(error, ValidationError):
        request.response.status_int = 400
        return {"error": "Validasi gagal.", "fields": error.messages}
    if isinstance(error, HTTPBadRequest):
        request.response.status_int = 400
        return {"error": error.detail or error.title}
    if isinstance(error, RecordNotFound):
        request.response.status_int = 404
    elif isinstance(error, BusinessConflict):
        request.response.status_int = 409
    else:
        request.response.status_int = 400
    return {"error": str(error)}


class ResourceViews:
    """Kelola status HTTP dan transaksi, lalu panggil service yang sesuai."""

    def __init__(self, request):
        self.request = request
        self.sessions = request.registry.session_factory

    def _id(self):
        """Ambil ID valid dari segmen URL."""
        try:
            return ItemIdSchema().load(self.request.matchdict)["id"]
        except ValidationError as error:
            raise RecordNotFound("Data tidak ditemukan.") from error

    def _payload(self):
        """Parse dan validasi body yang dikirim klien."""
        try:
            body = self.request.json_body
        except (ValueError, UnicodeError) as error:
            raise HTTPBadRequest("Body harus berupa JSON yang valid.") from error
        return self.schema.load(body)

    def index(self):
        """Kirim daftar resource dalam JSON."""
        with self.sessions() as session:
            return self.schema.dump(self.service(session).all(), many=True)

    def detail(self):
        """Kirim satu resource dalam JSON."""
        with self.sessions() as session:
            return self.schema.dump(self.service(session).get(self._id()))

    def create(self):
        """Validasi, buat resource, dan kirim status 201."""
        values = self._payload()
        with self.sessions.begin() as session:
            result = self.schema.dump(self.service(session).create(values))
        self.request.response.status_int = 201
        return result

    def update(self):
        """Ganti resource dengan data yang divalidasi."""
        with self.sessions.begin() as session:
            service = self.service(session)
            item = service.get(self._id())
            return self.schema.dump(service.update(item, self._payload()))

    def delete(self):
        """Hapus resource dan kirim respons 204 tanpa body."""
        with self.sessions.begin() as session:
            service = self.service(session)
            service.delete(service.get(self._id()))
        self.request.response.status_int = 204
        self.request.response.headers.pop("Content-Type", None)
        return self.request.response


@view_config(route_name="categories_list", renderer="json", attr="index")
@view_config(route_name="categories_detail", renderer="json", attr="detail")
@view_config(route_name="categories_create", renderer="json", attr="create")
@view_config(route_name="categories_update", renderer="json", attr="update")
@view_config(route_name="categories_delete", renderer="json", attr="delete")
class CategoryViews(ResourceViews):
    """Hubungkan HTTP kategori ke schema dan service kategori."""

    service = CategoryService
    schema = CategorySchema()


@view_config(route_name="equipment_list", renderer="json", attr="index")
@view_config(route_name="equipment_detail", renderer="json", attr="detail")
@view_config(route_name="equipment_create", renderer="json", attr="create")
@view_config(route_name="equipment_update", renderer="json", attr="update")
@view_config(route_name="equipment_delete", renderer="json", attr="delete")
class EquipmentViews(ResourceViews):
    """Hubungkan HTTP alat ke schema dan service alat."""

    service = EquipmentService
    schema = EquipmentSchema()
