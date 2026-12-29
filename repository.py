"""資料：所有 SQL（建表、新增、查詢、更新）。這裡不放商業規則。"""

import sqlite3
from contextlib import closing

import config


def connect():
    connection = sqlite3.connect(config.DB_FILE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    with closing(connect()) as connection, connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS repairs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                urgency TEXT NOT NULL,
                building TEXT NOT NULL,
                status TEXT NOT NULL
            )
            """
        )


def insert_repair(description, category, urgency, building, status):
    """新增一張報修單，回傳單號。"""
    with closing(connect()) as connection, connection:
        cursor = connection.execute(
            "INSERT INTO repairs (description, category, urgency, building, status)"
            " VALUES (?, ?, ?, ?, ?)",
            (description, category, urgency, building, status),
        )
        return cursor.lastrowid


def get_repair(repair_id):
    """用單號查一張報修單，找不到時回傳 None。"""
    with closing(connect()) as connection:
        row = connection.execute(
            "SELECT * FROM repairs WHERE id = ?", (repair_id,)
        ).fetchone()
        return dict(row) if row else None


def list_repairs(category=None):
    """查詢報修單，沒有指定類別時回傳全部。"""
    with closing(connect()) as connection:
        if category is None:
            rows = connection.execute("SELECT * FROM repairs").fetchall()
        else:
            rows = connection.execute(
                "SELECT * FROM repairs WHERE category = ?", (category,)
            ).fetchall()
        return [dict(row) for row in rows]


def update_status(repair_id, status):
    with closing(connect()) as connection, connection:
        connection.execute(
            "UPDATE repairs SET status = ? WHERE id = ?", (status, repair_id)
        )
