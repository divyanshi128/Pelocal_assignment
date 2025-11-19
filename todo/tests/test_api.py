import os
import tempfile
import json
import pytest
from django.conf import settings
from django.test import Client
from todo import db

@pytest.fixture(autouse=True)
def use_temp_db(monkeypatch, tmp_path):
    # Point DB to a temp file per test run
    tmp_db = tmp_path / "test_todo.db"
    monkeypatch.setenv("DB_PATH", str(tmp_db))
    # re-import settings DB_PATH
    settings.DB_PATH = str(tmp_db)
    # initialize DB
    db.init_db()
    yield
    # cleanup handled by tmp_path

def test_create_and_list_tasks():
    client = Client()
    payload = {"title": "test1", "description": "desc", "due_date": "2025-11-21", "status": "pending"}
    res = client.post("/api/tasks/", data=json.dumps(payload), content_type="application/json")
    assert res.status_code == 201
    data = res.json()
    assert data["title"] == "test1"
    # list
    res = client.get("/api/tasks/")
    assert res.status_code == 200
    tasks = res.json().get("tasks", [])
    assert any(t["title"] == "test1" for t in tasks)

def test_update_and_delete():
    client = Client()
    # create
    res = client.post("/api/tasks/", data=json.dumps({"title":"t2"}), content_type="application/json")
    assert res.status_code == 201
    tid = res.json()["id"]
    # update
    res = client.put(f"/api/tasks/{tid}/", data=json.dumps({"status":"done"}), content_type="application/json")
    assert res.status_code == 200
    assert res.json()["status"] == "done"
    # delete
    res = client.delete(f"/api/tasks/{tid}/")
    assert res.status_code == 200
    # ensure gone
    res = client.get(f"/api/tasks/{tid}/")
    assert res.status_code == 404
