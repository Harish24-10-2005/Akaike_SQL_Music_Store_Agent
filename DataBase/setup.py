import os
import sqlite3
from pathlib import Path
from langchain_community.utilities import SQLDatabase

current_dir = Path(__file__).parent
DB_PATH = current_dir / "Chinook_Sqlite.sqlite"

if not DB_PATH.exists():
    raise FileNotFoundError(
        f"Database not found at {DB_PATH}. "
    )


def get_sqlite_connection() -> sqlite3.Connection:
    return sqlite3.connect(str(DB_PATH))


def get_langchain_db() -> SQLDatabase:
    uri = f"sqlite:///{DB_PATH.as_posix()}"
    return SQLDatabase.from_uri(uri)


db = get_langchain_db()
