"""API and persistence tests for wishlists."""

from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import app.main as main_module
from app.database.connection import get_db


@pytest.fixture
def app_with_test_db(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> Iterator[FastAPI]:
    """Use an isolated file-backed SQLite database for each test."""
    database_path = tmp_path / "test.db"
    test_engine = create_engine(
        f"sqlite:///{database_path.as_posix()}",
        connect_args={"check_same_thread": False},
    )
    monkeypatch.setattr(main_module, "engine", test_engine)
    test_session_factory = sessionmaker(bind=test_engine, autoflush=False)

    def override_get_db() -> Iterator:
        with test_session_factory() as session:
            yield session

    main_module.app.dependency_overrides[get_db] = override_get_db
    yield main_module.app
    main_module.app.dependency_overrides.clear()
    test_engine.dispose()


def test_create_and_retrieve_wishlist(app_with_test_db: FastAPI) -> None:
    with TestClient(app_with_test_db) as client:
        created = client.post("/wishlists", json={"name": "Holiday ideas"})
        assert created.status_code == 201
        assert created.json() == {"id": 1, "name": "Holiday ideas"}

        retrieved = client.get("/wishlists")
        assert retrieved.status_code == 200
        assert retrieved.json() == [{"id": 1, "name": "Holiday ideas"}]


def test_rejects_empty_and_whitespace_names(app_with_test_db: FastAPI) -> None:
    with TestClient(app_with_test_db) as client:
        for value in ("", "   "):
            response = client.post("/wishlists", json={"name": value})
            assert response.status_code == 422

        missing_name = client.post("/wishlists", json={})
        assert missing_name.status_code == 422


def test_wishlist_persists_across_application_restart(
    app_with_test_db: FastAPI,
) -> None:
    with TestClient(app_with_test_db) as first_client:
        created = first_client.post("/wishlists", json={"name": "Saved list"})
        assert created.status_code == 201

    with TestClient(app_with_test_db) as restarted_client:
        retrieved = restarted_client.get("/wishlists")
        assert retrieved.status_code == 200
        assert retrieved.json() == [{"id": 1, "name": "Saved list"}]