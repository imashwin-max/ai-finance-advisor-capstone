from app.config import Settings, settings


def test_default_settings_values():
    assert settings.database_url.startswith("sqlite")
    assert settings.access_token_expire_minutes == 60
    assert settings.secret_key


def test_settings_override_via_kwargs():
    custom = Settings(
        database_url="postgresql://localhost/db",
        secret_key="abc",
        access_token_expire_minutes=5,
    )
    assert custom.database_url == "postgresql://localhost/db"
    assert custom.secret_key == "abc"
    assert custom.access_token_expire_minutes == 5
