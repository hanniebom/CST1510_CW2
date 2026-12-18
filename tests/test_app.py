import sqlite3
from app_model.schema import create_user_table
from app_model.users import login_user, register_user

def test_register_and_login():
    conn = sqlite3.connect(":memory:")
    create_user_table(conn)
    ok, _ = register_user(conn, "hannie", "secret123")
    assert ok is True
    assert login_user(conn, "hannie", "secret123")[0] is True
    assert login_user(conn, "hannie", "wrongpass")[0] is False
    conn.close()