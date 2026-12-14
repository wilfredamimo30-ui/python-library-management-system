
# Python Library Management System

A command-line Library Management System built with Python and SQLite. The application allows users to manage a collection of books through an interactive menu, with persistent storage in an SQLite database.

## Features

- View all available books.
- Add new books to the library.
- Search for books using partial title matches.
- Remove books by title.
- Prevent duplicate book entries, including case-insensitive duplicates.
- Store book records persistently using SQLite.
- Automatically initialize the database with sample books.
- Validate user input and handle invalid menu selections.

## Technologies Used

- Python 3
- SQLite
- Python `sqlite3` module
- Python `unittest` module

## Project Structure

```text
python-library-management-system/
│
├── data/
│   └── library.db
│
├── docs/
│
├── screenshots/
│
├── tests/
│   └── test_database.py
│
├── database.py
├── main.py
├── library_managements_v1.py
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or later
- No external Python packages required.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/wilfredamimo30-ui/python-library-management-system.git
```

Navigate into the project directory:

```bash
cd python-library-management-system
```

Run the application:

```bash
python3 main.py
```

The application initializes the SQLite database automatically if it does not already exist.

## Running Automated Tests

The project includes automated unit tests covering database operations.

Run the tests from the project root:

```bash
python3 -m unittest discover -s tests -v
```

The test suite uses temporary databases to avoid modifying the application's actual library database.

## Database

The application uses SQLite for persistent data storage.

The database contains a `books` table with:
- A unique book ID.
- A book title.
- Case-insensitive duplicate prevention.

## Future Improvements

- Add book categories and author information.
- Introduce a graphical user interface.
- Add book borrowing and return management.
- Improve reporting and library statistics.

## Author

**Wilfred Amimo**

GitHub: https://github.com/wilfredamimo30-ui
