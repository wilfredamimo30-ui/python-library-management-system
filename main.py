
# Python Library Management System
# Version 2.0 - Interactive CLI Application

books = [
    "The Alchemist",
    "1984",
    "Pride and Prejudice",
    "To Kill a Mockingbird",
    "The Great Gatsby"
]


def display_books():
    """Display all books in the library."""
    print("\n========== AVAILABLE BOOKS ==========")

    if not books:
        print("No books are currently available.")
        return

    for number, book in enumerate(books, start=1):
        print(f"{number}. {book}")

    print(f"\nTotal books: {len(books)}")


def add_book():
    """Add a new book to the library."""
    title = input("\nEnter the book title: ").strip()

    if not title:
        print("Book title cannot be empty.")
        return

    if any(book.lower() == title.lower() for book in books):
        print("This book already exists in the library.")
        return

    books.append(title)
    books.sort()

    print(f"Successfully added: {title}")


def search_book():
    """Search for a book by title."""
    title = input("\nEnter the title to search: ").strip()

    if not title:
        print("Please enter a book title.")
        return

    matches = [
        book for book in books
        if title.lower() in book.lower()
    ]

    if matches:
        print("\nSearch results:")
        for book in matches:
            print(f"- {book}")
    else:
        print("No matching book was found.")


def remove_book():
    """Remove a book from the library."""
    title = input("\nEnter the title to remove: ").strip()

    for book in books:
        if book.lower() == title.lower():
            books.remove(book)
            print(f"Successfully removed: {book}")
            return

    print("Book not found in the library.")


def main():
    """Run the library management menu."""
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
