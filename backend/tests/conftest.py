import shutil
from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.db import reset_engine


@pytest.fixture(autouse=True)
def set_test_environment(monkeypatch: pytest.MonkeyPatch) -> Generator[None, None, None]:
    upload_dir = Path.cwd() / ".test_uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setenv("DATABASE_URL", "sqlite:///:memory:")
    monkeypatch.setenv("SECRET_KEY", "test-secret-key-with-enough-length-12345")
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("AUTH_COOKIE_NAME", "agritwin_session")
    monkeypatch.setenv("UPLOAD_DIR", str(upload_dir))
    get_settings.cache_clear()
    reset_engine()
    yield
    reset_engine()
    get_settings.cache_clear()
    shutil.rmtree(upload_dir, ignore_errors=True)


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    from app.main import create_app

    app = create_app()
    with TestClient(app) as test_client:
        yield test_client
