
# Python Library Management System

A command-line Library Management System built with Python and SQLite. It allows users to manage a collection of books through an interactive menu, with persistent database storage.

## Features

- View all available books.
- Add new books.
- Search using partial book titles.
- Remove books by title.
- Prevent duplicate entries, including case-insensitive duplicates.
- Store book records persistently using SQLite.
- Automatically initialize the database with sample books.
- Validate user input and handle invalid menu selections.

## Technologies Used

- Python 3
- SQLite
- Python `sqlite3` module
- Python `unittest` module

## Screenshots

### Application Main Menu

![Application Main Menu](screenshots/main-menu.png)

### Book Management

![Book Management](screenshots/book-management.png)

### Automated Test Results

![Automated Test Results](screenshots/automated-tests.png)

## Project Structure

```text
python-library-management-system/
├── data/
│   └── library.db
├── docs/
├── screenshots/
│   ├── main-menu.png
│   ├── book-management.png
│   └── automated-tests.png
├── tests/
│   └── test_database.py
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

Navigate into the project:

```bash
cd python-library-management-system
```

Run the application:

```bash
python3 main.py
```

The SQLite database is initialized automatically when the application starts.

## Running Automated Tests

Run the test suite from the project root:

```bash
python3 -m unittest discover -s tests -v
```

The project includes seven automated unit tests covering database initialization, adding books, duplicate prevention, searching, removing books, and empty database handling.

Tests use temporary databases and do not modify the application's main database.

## Database

The application uses SQLite for persistent storage.

The `books` table contains:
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
