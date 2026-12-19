
import sqlite3
import json

DB_NAME = "reliability.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS test_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            test_name TEXT,
            model TEXT,
            expected_tool TEXT,
            actual_tool TEXT,
            expected_arguments TEXT,
            actual_arguments TEXT,
            passed INTEGER,
            details TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_run(result):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO test_runs (
            test_name,
            model,
            expected_tool,
            actual_tool,
            expected_arguments,
            actual_arguments,
            passed,
            details
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        result.get("test_name"),
        result.get("model"),
        result.get("expected_tool"),
        result.get("actual_tool"),
        json.dumps(result.get("expected_arguments", {})),
        json.dumps(result.get("actual_arguments", {})),
        int(result.get("passed", False)),
        json.dumps(result.get("details", {}))
    ))

    conn.commit()
    conn.close()


def get_all_runs():
    conn = get_connection()
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM test_runs ORDER BY id DESC")

    results = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return results
