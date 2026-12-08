import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "my_contacts.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    return connection
