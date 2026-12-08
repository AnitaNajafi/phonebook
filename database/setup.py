
import sqlite3
from database.connection import DATABASE_PATH


def initialize_database():
    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT,
            phone_number TEXT NOT NULL UNIQUE,
            alternative_phone TEXT,
            email TEXT,
            address TEXT,
            description TEXT
        )
    """)

    connection.commit()
    connection.close()
