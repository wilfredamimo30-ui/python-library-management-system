
import unittest
import tempfile
from pathlib import Path

import database


class TestLibraryDatabase(unittest.TestCase):

    def setUp(self):
        """Create a separate temporary database for each test."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_path = database.DATABASE_PATH

        database.DATABASE_PATH = (
            Path(self.temp_dir.name) / "test_library.db"
        )

        database.initialize_database()

    def tearDown(self):
        """Restore the original database path."""
        database.DATABASE_PATH = self.original_path
        self.temp_dir.cleanup()

    def test_initial_books_are_loaded(self):
        books = database.get_all_books()

        self.assertEqual(len(books), 5)

    def test_add_book(self):
        result = database.add_book("Python Crash Course")

        self.assertTrue(result)

        books = database.get_all_books()
        titles = [book[1] for book in books]

        self.assertIn("Python Crash Course", titles)

    def test_duplicate_books_are_rejected(self):
        first_attempt = database.add_book("Clean Code")
        second_attempt = database.add_book("clean code")

        self.assertTrue(first_attempt)
        self.assertFalse(second_attempt)

    def test_partial_search(self):
        results = database.search_books("Alchemist")

        self.assertTrue(
            any(book[1] == "The Alchemist" for book in results)
        )

    def test_remove_book(self):
        result = database.remove_book("The Alchemist")

        self.assertTrue(result)

        titles = [
            book[1] for book in database.get_all_books()
        ]

        self.assertNotIn("The Alchemist", titles)

    def test_remove_nonexistent_book(self):
        result = database.remove_book("Unknown Book")

        self.assertFalse(result)

    def test_empty_database(self):
        for book in database.get_all_books():
            database.remove_book(book[1])

        self.assertEqual(database.get_all_books(), [])


if __name__ == "__main__":
    unittest.main()
