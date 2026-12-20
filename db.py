"""SQLite by default; MySQL when DB_ENGINE=mysql."""
import sqlite3, os
from contextlib import contextmanager
from flask import current_app

class Database:
    def __init__(self):
        self.mysql = current_app.config["DB_ENGINE"] == "mysql"
        if self.mysql:
            import mysql.connector
            self.connection = mysql.connector.connect(
                host=os.getenv("MYSQL_HOST", "localhost"),
                port=int(os.getenv("MYSQL_PORT", "3306")),
                user=os.getenv("MYSQL_USER", "root"),
                password=os.getenv("MYSQL_PASSWORD", ""),
                database=os.getenv("MYSQL_DATABASE", "interviewpulse"),
                charset="utf8mb4")
        else:
            self.connection = sqlite3.connect(current_app.config["DB_PATH"], timeout=20)
            self.connection.row_factory = sqlite3.Row
    def query(self, sql, params=()):
        cur = self.connection.cursor(dictionary=True) if self.mysql else self.connection.cursor()
        try:
            cur.execute(sql.replace("?", "%s") if self.mysql else sql, params)
            if cur.description: return [dict(row) for row in cur.fetchall()]
            return cur.rowcount
        finally: cur.close()
    def one(self, sql, params=()):
        rows = self.query(sql, params)
        return rows[0] if rows else None

@contextmanager
def database():
    db = Database()
    try:
        yield db
        db.connection.commit()
    except Exception:
        db.connection.rollback()
        raise
    finally:
        db.connection.close()

def init_db():
    with database() as db:
        db.query("""CREATE TABLE IF NOT EXISTS interviews (
            id VARCHAR(36) PRIMARY KEY,
            owner VARCHAR(36) NOT NULL,
            kind VARCHAR(15) NOT NULL,
            role VARCHAR(60) NOT NULL,
            difficulty VARCHAR(20) NOT NULL,
            created_at VARCHAR(32) NOT NULL,
            completed_at VARCHAR(32),
            source VARCHAR(40) NOT NULL,
            questions TEXT NOT NULL,
            results TEXT NOT NULL,
            version INT NOT NULL DEFAULT 0
        )""".replace("questions TEXT", "questions LONGTEXT").replace("results TEXT", "results LONGTEXT") if db.mysql else """
        CREATE TABLE IF NOT EXISTS interviews (
            id TEXT PRIMARY KEY, owner TEXT NOT NULL, kind TEXT NOT NULL, role TEXT NOT NULL,
            difficulty TEXT NOT NULL, created_at TEXT NOT NULL, completed_at TEXT,
            source TEXT NOT NULL, questions TEXT NOT NULL, results TEXT NOT NULL, version INTEGER NOT NULL DEFAULT 0
        )""")
