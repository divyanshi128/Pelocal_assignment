import json
import pytest
from django.test import Client
from django.conf import settings
from todo import db

@pytest.fixture(autouse=True)
def use_temp_db(monkeypatch, tmp_path):
    tmp_db = tmp_path / "test_todo_extra.db"
    monkeypatch.setenv("DB_PATH", str(tmp_db))
    settings.DB_PATH = str(tmp_db)
    db.init_db()
    yield

def test_post_invalid_json_returns_400():
    client = Client()
    res = client.post("/api/tasks/", data="not-json", content_type="application/json")
    assert res.status_code == 400

def test_post_missing_title_returns_400():
    client = Client()
    payload = {"description": "no title"}
    res = client.post("/api/tasks/", data=json.dumps(payload), content_type="application/json")
    assert res.status_code == 400

def test_get_nonexistent_task_returns_404():
    client = Client()
    res = client.get("/api/tasks/9999/")
    assert res.status_code == 404

def test_put_nonexistent_task_returns_404():
    client = Client()
    res = client.put("/api/tasks/9999/", data=json.dumps({"status":"done"}), content_type="application/json")
    assert res.status_code == 404

def test_delete_nonexistent_task_returns_404():
    client = Client()
    res = client.delete("/api/tasks/9999/")
    assert res.status_code == 404

def test_migrate_db_http_endpoint_exists():
    client = Client()
    res = client.get("/manage/migrate_db/")
    assert res.status_code in (200, 500)

def test_view_exception_handler_catches_unexpected(monkeypatch):
    client = Client()
    monkeypatch.setattr(db, "fetch_all_tasks", lambda: (_ for _ in ()).throw(Exception("boom")))
    res = client.get("/api/tasks/")
    assert res.status_code == 500
