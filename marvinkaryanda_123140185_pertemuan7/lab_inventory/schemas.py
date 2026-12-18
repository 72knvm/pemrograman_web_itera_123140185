"""Skema Marshmallow untuk payload, parameter URL, dan respons API."""

from marshmallow import Schema, ValidationError, fields, pre_load, validate

MAX_INTEGER = 2_147_483_647


class TrimmedString(fields.String):
    """Bersihkan spasi luar sebelum memvalidasi isi teks."""

    def _deserialize(self, value, attr, data, **kwargs):
        value = super()._deserialize(value, attr, data, **kwargs).strip()
        if "\x00" in value:
            raise ValidationError("Teks mengandung karakter yang tidak valid.")
        return value


class CategorySchema(Schema):
    """Periksa input kategori dan bentuk JSON kategori saat dikeluarkan."""

    id = fields.Integer(dump_only=True)
    name = TrimmedString(required=True, validate=validate.Length(min=2, max=80))
    description = TrimmedString(load_default="", validate=validate.Length(max=240))


class EquipmentSchema(Schema):
    """Periksa input alat dan serialisasikan detail kategori terkait."""

    id = fields.Integer(dump_only=True)
    code = TrimmedString(
        required=True,
        validate=[
            validate.Length(min=2, max=30),
            validate.Regexp(r"^[A-Za-z0-9_-]+$"),
        ],
    )
    name = TrimmedString(required=True, validate=validate.Length(min=2, max=120))
    quantity = fields.Integer(
        required=True, strict=True, validate=validate.Range(min=0, max=MAX_INTEGER)
    )
    category_id = fields.Integer(
        required=True, strict=True, validate=validate.Range(min=1, max=MAX_INTEGER)
    )
    category = fields.Nested(CategorySchema, dump_only=True)

    @pre_load
    def normalize_code(self, data, **_kwargs):
        """Samakan kode inventaris menjadi huruf besar."""
        if isinstance(data, dict) and isinstance(data.get("code"), str):
            return {**data, "code": data["code"].upper()}
        return data


class ItemIdSchema(Schema):
    """Validasi ID yang diterima melalui URL."""

    id = fields.Integer(required=True, validate=validate.Range(min=1, max=MAX_INTEGER))
