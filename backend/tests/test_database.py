from unittest.mock import patch

from app import database


def test_get_db_yields_and_closes():
    gen = database.get_db()
    db = next(gen)
    assert db is not None
    with patch.object(db, "close") as mock_close:
        gen.close()
        mock_close.assert_called_once()


def test_sqlite_uses_check_same_thread_arg():
    # The default configuration targets SQLite, so the special connect arg
    # required for SQLite + threaded servers must be present.
    assert database.connect_args == {"check_same_thread": False}


def test_base_is_declarative():
    assert hasattr(database.Base, "metadata")
