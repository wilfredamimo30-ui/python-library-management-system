
# Python Library Management System
# Version 3.0 - SQLite Database Integration

from database import (
    initialize_database,
    get_all_books,
    add_book as save_book,
    search_books,
    remove_book as delete_book
)


def display_books():
    """Display all books stored in the database."""
    books = get_all_books()

    print("\n========== AVAILABLE BOOKS ==========")

    if not books:
        print("No books are currently available.")
        return

    for number, book in enumerate(books, start=1):
        print(f"{number}. {book[1]}")

    print(f"\nTotal books: {len(books)}")


def add_book():
    """Add a new book to the database."""
    title = input("\nEnter the book title: ").strip()

    if not title:
        print("Book title cannot be empty.")
        return

    if save_book(title):
        print(f"Successfully added: {title}")
    else:
        print("This book already exists in the library.")


def search_book():
    """Search for a book by title."""
    title = input("\nEnter the title to search: ").strip()

    if not title:
        print("Please enter a book title.")
        return

    matches = search_books(title)

    if matches:
        print("\nSearch results:")
        for book in matches:
            print(f"- {book[1]}")
    else:
        print("No matching book was found.")


def remove_book():
    """Remove a book from the database."""
    title = input("\nEnter the title to remove: ").strip()

    if not title:
        print("Please enter a book title.")
        return

    if delete_book(title):
        print(f"Successfully removed: {title}")
    else:
        print("Book not found in the library.")


def main():
    """Run the library management application."""
    initialize_database()

    while True:
        print("\n====================================")
        print("     LIBRARY MANAGEMENT SYSTEM")
        print("====================================")
        print("1. View all books")
        print("2. Add a book")
        print("3. Search for a book")
        print("4. Remove a book")
        print("5. Exit")
        print("====================================")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            display_books()
        elif choice == "2":
            add_book()
        elif choice == "3":
            search_book()
        elif choice == "4":
            remove_book()
        elif choice == "5":
            print("\nThank you for using the Library Management System.")
            break
        else:
            print("Invalid option. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()

