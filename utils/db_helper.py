import sqlite3
from pathlib import Path
from typing import Any

class DBHelper:
    """Small SQLite helper for framework demos. Replace connection details/query for your AUT."""
    def __init__(self, db_path: str = "test_data/demo.db"):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)

    def execute_query(self, query: str, params: tuple = ()) -> list[tuple[Any, ...]]:
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.execute(query, params)
            return cursor.fetchall()

    def close(self):
        pass  # Connections are managed with a context manager.
