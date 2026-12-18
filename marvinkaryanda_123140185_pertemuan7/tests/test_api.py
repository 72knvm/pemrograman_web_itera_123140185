"""Uji endpoint HTTP yang terhubung ke skema hasil migrasi."""

from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from webtest import TestApp as Client

from lab_inventory import main

PROJECT_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Buat database SQLite baru untuk setiap skenario tanpa memakai .env."""
    url = "sqlite:///" + (tmp_path / "inventory.sqlite").as_posix()
    monkeypatch.setenv("DATABASE_URL", url)
    config = Config(str(PROJECT_ROOT / "alembic.ini"))
    command.upgrade(config, "head")
    return Client(main({}, **{"sqlalchemy.url": url}))


def create_category(client, name="Alat ukur"):
    """Tambahkan satu kategori sebagai data awal tes."""
    return client.post_json("/api/categories", {"name": name}, status=201).json


def equipment_data(category_id, **overrides):
    """Buat body alat yang bisa disesuaikan oleh skenario tes."""
    return {
        "code": "uk-01",
        "name": "Multimeter",
        "quantity": 3,
        "category_id": category_id,
        **overrides,
    }


def test_category_crud(client):
    category = create_category(client)
    url = f"/api/categories/{category['id']}"
    assert client.get("/api/categories").json == [category]
    assert client.get(url).json["name"] == "Alat ukur"
    updated = client.put_json(url, {"name": "Elektronika", "description": "Alat ukur"})
    assert updated.json["name"] == "Elektronika"
    client.delete(url, status=204)
    client.get(url, status=404)
    assert client.get("/api/categories").json == []


def test_equipment_crud_and_relationship(client):
    category = create_category(client)
    other = create_category(client, "Elektronika")
    created = client.post_json(
        "/api/equipment", equipment_data(category["id"]), status=201
    ).json
    url = f"/api/equipment/{created['id']}"
    assert created["code"] == "UK-01"
    assert created["category"] == category
    assert client.get("/api/equipment").json == [created]

    updated = client.put_json(url, equipment_data(other["id"], quantity=5)).json
    assert updated["quantity"] == 5
    assert updated["category"] == other
    assert client.get(url).json == updated
    client.delete(url, status=204)
    client.get(url, status=404)
    assert client.get("/api/equipment").json == []


@pytest.mark.parametrize("quantity", [-1, "3", 0.5, True])
def test_rejects_invalid_quantity(client, quantity):
    category = create_category(client)
    response = client.post_json(
        "/api/equipment", equipment_data(category["id"], quantity=quantity), status=400
    )
    assert "quantity" in response.json["fields"]


def test_rejects_unknown_category(client):
    response = client.post_json("/api/equipment", equipment_data(1000), status=400)
    assert "Kategori" in response.json["error"]
    assert client.get("/api/equipment").json == []


def test_category_in_use_cannot_be_deleted(client):
    category = create_category(client)
    created = client.post_json(
        "/api/equipment", equipment_data(category["id"]), status=201
    )
    url = f"/api/categories/{category['id']}"
    client.delete(url, status=409)
    assert client.get(url).json == category
    client.delete(f"/api/equipment/{created.json['id']}", status=204)
    client.delete(url, status=204)


def test_duplicate_inventory_code_leaves_first_record(client):
    category = create_category(client)
    body = equipment_data(category["id"])
    created = client.post_json("/api/equipment", body, status=201).json
    client.post_json("/api/equipment", {**body, "code": "UK-01"}, status=409)
    assert client.get("/api/equipment").json == [created]


def test_malformed_json_and_unknown_field(client):
    client.post("/api/categories", "{", content_type="application/json", status=400)
    response = client.post_json(
        "/api/categories", {"name": "Optik", "typo": 1}, status=400
    )
    assert "typo" in response.json["fields"]
