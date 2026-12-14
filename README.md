
# Python Library Management System

An interactive command-line library management application built with Python and SQLite. The application allows users to manage a collection of books while maintaining records in a persistent database.

## Features

- View all available books.
- Add new books to the library.
- Prevent duplicate book entries.
- Search using full or partial book titles.
- Remove books from the collection.
- Automatically sort books alphabetically.
- Store book records permanently using SQLite.
- Automatically initialize the database with sample books.
- Validate empty inputs and invalid menu selections.

## Technologies

- Python 3
- SQLite
- Python sqlite3 module
- Git and GitHub

## Requirements

- Python 3. No external Python packages are required.

## Installation and Usage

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

The SQLite database is automatically created in the `data/` directory when the application first runs.

## Project Structure

```text
python-library-management-system/
├── main.py
├── database.py
├── data/
│   └── library.db
├── README.md
├── .gitignore
└── library_managements_v1.py
```

## Future Improvements

- Borrower registration and management.
- Book borrowing and return tracking.
- Automated unit testing.
- Improved database reporting.

## Project Background

This project builds on Python programming fundamentals, extending basic list and tuple exercises into an interactive application with persistent SQLite storage.
