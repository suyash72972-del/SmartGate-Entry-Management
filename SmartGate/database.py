import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "smartgate.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                phone_number TEXT NOT NULL,
                person_type TEXT NOT NULL,
                department_or_host TEXT NOT NULL,
                purpose TEXT NOT NULL,
                visit_date TEXT NOT NULL,
                check_in_time TEXT NOT NULL,
                check_out_time TEXT,
                remarks TEXT
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def add_entry(data):
    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            INSERT INTO entries (
                full_name,
                phone_number,
                person_type,
                department_or_host,
                purpose,
                visit_date,
                check_in_time,
                check_out_time,
                remarks
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["full_name"],
                data["phone_number"],
                data["person_type"],
                data["department_or_host"],
                data["purpose"],
                data["visit_date"],
                data["check_in_time"],
                data.get("check_out_time") or "",
                data.get("remarks") or "",
            ),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def get_all_entries():
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT id, full_name, phone_number, person_type, department_or_host,
                   purpose, visit_date, check_in_time, check_out_time, remarks
            FROM entries
            ORDER BY id DESC
            """
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def search_entries(term):
    conn = get_connection()
    try:
        search_term = f"%{term}%"
        rows = conn.execute(
            """
            SELECT id, full_name, phone_number, person_type, department_or_host,
                   purpose, visit_date, check_in_time, check_out_time, remarks
            FROM entries
            WHERE full_name LIKE ? OR phone_number LIKE ?
            ORDER BY id DESC
            """,
            (search_term, search_term),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def update_entry(entry_id, data):
    conn = get_connection()
    try:
        conn.execute(
            """
            UPDATE entries
            SET full_name = ?,
                phone_number = ?,
                person_type = ?,
                department_or_host = ?,
                purpose = ?,
                visit_date = ?,
                check_in_time = ?,
                check_out_time = ?,
                remarks = ?
            WHERE id = ?
            """,
            (
                data["full_name"],
                data["phone_number"],
                data["person_type"],
                data["department_or_host"],
                data["purpose"],
                data["visit_date"],
                data["check_in_time"],
                data.get("check_out_time") or "",
                data.get("remarks") or "",
                entry_id,
            ),
        )
        conn.commit()
    finally:
        conn.close()


def delete_entry(entry_id):
    conn = get_connection()
    try:
        conn.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
        conn.commit()
    finally:
        conn.close()


def delete_all_entries():
    conn = get_connection()
    try:
        conn.execute("DELETE FROM entries")
        conn.commit()
    finally:
        conn.close()


def get_today_count(today_date):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT COUNT(*) AS count FROM entries WHERE visit_date = ?",
            (today_date,),
        ).fetchone()
        return row["count"] if row else 0
    finally:
        conn.close()


def get_entries_for_date(today_date):
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT id, full_name, phone_number, person_type, department_or_host,
                   purpose, visit_date, check_in_time, check_out_time, remarks
            FROM entries
            WHERE visit_date = ?
            ORDER BY id DESC
            """,
            (today_date,),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def get_person_type_counts():
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT person_type, COUNT(*) AS count FROM entries GROUP BY person_type"
        ).fetchall()
        counts = {row["person_type"]: row["count"] for row in rows}
        return counts.get("Visitor", 0), counts.get("Intern", 0)
    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")
