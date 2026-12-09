"""Робота з базою SQLite: одна таблиця students (без GUI)."""

import sqlite3
from pathlib import Path


class StudentDatabase:

    def __init__(self, path: Path | str):
        self.connection = sqlite3.connect(path)
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                name    TEXT NOT NULL,
                grp     TEXT NOT NULL,
                average REAL NOT NULL
            )
        """)
        self.connection.commit()

    def add(self, name: str, group: str, average: float) -> int:
        cursor = self.connection.execute(
            "INSERT INTO students (name, grp, average) VALUES (?, ?, ?)",
            (name, group, average))
        self.connection.commit()
        return cursor.lastrowid

    def get_all(self) -> list[tuple]:
        return self.connection.execute(
            "SELECT id, name, grp, average FROM students ORDER BY id").fetchall()

    def update(self, student_id: int, name: str, group: str, average: float) -> None:
        self.connection.execute(
            "UPDATE students SET name = ?, grp = ?, average = ? WHERE id = ?",
            (name, group, average, student_id))
        self.connection.commit()

    def delete(self, student_id: int) -> None:
        self.connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()
