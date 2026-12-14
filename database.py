
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "data" / "library.db"

DEFAULT_BOOKS = [
    "The Alchemist",
    "1984",
    "Pride and Prejudice",
    "To Kill a Mockingbird",
    "The Great Gatsby"
]


def get_connection():
    """Create a connection to the library database."""
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    """Create the books table and insert initial books if empty."""
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL COLLATE NOCASE UNIQUE
            )
        """)

        count = connection.execute(
            "SELECT COUNT(*) FROM books"
        ).fetchone()[0]

        if count == 0:
            connection.executemany(
                "INSERT INTO books (title) VALUES (?)",
                [(title,) for title in DEFAULT_BOOKS]
            )


def get_all_books():
    """Return all books in alphabetical order."""
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT id, title FROM books ORDER BY title COLLATE NOCASE"
        ).fetchall()

    return rows


def add_book(title):
    """Add a book and prevent duplicate titles."""
    try:
        with get_connection() as connection:
            connection.execute(
                "INSERT INTO books (title) VALUES (?)",
                (title,)
            )
        return True

    except sqlite3.IntegrityError:
        return False


def search_books(keyword):
    """Find books using a partial title match."""
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT id, title FROM books
            WHERE title LIKE ? ESCAPE '\\'
            ORDER BY title COLLATE NOCASE
            """,
            (f"%{keyword.replace(chr(92), chr(92) * 2).replace('%', chr(92) + '%').replace('_', chr(92) + '_')}%",)
        ).fetchall()

    return rows


def remove_book(title):
    """Remove a book by its exact title."""
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM books WHERE title = ?",
            (title,)
        )

    return cursor.rowcount > 0
