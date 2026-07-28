import importlib.util
import os
from pathlib import Path
from types import ModuleType
from unittest.mock import patch

import pytest
from django.core.exceptions import ImproperlyConfigured

SETTINGS_PATH = (
    Path(__file__).resolve().parents[1] / "src/fancy_restaurant_reservation/settings.py"
)


def load_settings(environment: dict[str, str]) -> ModuleType:
    """Load settings in an isolated environment for configuration tests."""
    with patch.dict(os.environ, environment, clear=True):
        spec = importlib.util.spec_from_file_location("test_settings", SETTINGS_PATH)
        assert spec is not None
        assert spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module


def test_settings_use_sqlite_and_debug_locally() -> None:
    settings = load_settings({})

    assert settings.DEBUG is True
    assert settings.DATABASES["default"]["ENGINE"] == "django.db.backends.sqlite3"
    assert settings.ALLOWED_HOSTS == []
    assert settings.CSRF_TRUSTED_ORIGINS == []


def test_settings_use_postgresql_in_production() -> None:
    settings = load_settings(
        {
            "DATABASE_URL": "postgresql://user:password@db.example.com:5432/reservations",
            "SECRET_KEY": "test-secret-key",
            "DEBUG": "False",
            "ALLOWED_HOSTS": "restaurant.onrender.com",
            "CSRF_TRUSTED_ORIGINS": "https://restaurant.onrender.com",
        }
    )

    assert settings.DEBUG is False
    assert settings.DATABASES["default"]["ENGINE"] == "django.db.backends.postgresql"
    assert settings.ALLOWED_HOSTS == ["restaurant.onrender.com"]
    assert settings.CSRF_TRUSTED_ORIGINS == ["https://restaurant.onrender.com"]
    assert settings.SECURE_SSL_REDIRECT is True
    assert settings.SESSION_COOKIE_SECURE is True
    assert settings.SECURE_HSTS_PRELOAD is True
    assert (
        settings.STORAGES["staticfiles"]["BACKEND"]
        == "whitenoise.storage.CompressedManifestStaticFilesStorage"
    )


@pytest.mark.parametrize(
    "environment",
    [
        {"DATABASE_URL": "postgresql://db.example.com/reservations"},
        {
            "DATABASE_URL": "postgresql://db.example.com/reservations",
            "SECRET_KEY": "test-secret-key",
            "DEBUG": "False",
        },
    ],
)
def test_production_settings_require_secret_hosts_and_csrf_origins(
    environment: dict[str, str],
) -> None:
    with pytest.raises(ImproperlyConfigured):
        load_settings(environment)


def test_production_settings_reject_debug_mode() -> None:
    with pytest.raises(ImproperlyConfigured, match="DEBUG must be False"):
        load_settings(
            {
                "DATABASE_URL": "postgresql://db.example.com/reservations",
                "SECRET_KEY": "test-secret-key",
                "DEBUG": "True",
                "ALLOWED_HOSTS": "restaurant.onrender.com",
                "CSRF_TRUSTED_ORIGINS": "https://restaurant.onrender.com",
            }
        )
