
# CS 1101: Library Management System
# Questions 1–4

# ==========================================
# QUESTION 1: Managing a list of book titles
# ==========================================

books = [
    "The Alchemist",
    "1984",
    "Moby Dick",
    "Pride and Prejudice"
]

print("QUESTION 1: BOOK MANAGEMENT")
print("Original book list:", books)

# Add two books
books.append("To Kill a Mockingbird")
books.append("The Great Gatsby")

print("After adding two books:", books)

# Remove a damaged book
books.remove("Moby Dick")

print("After removing the damaged book:", books)

# Sort alphabetically
books.sort()

print("Final sorted book list:", books)


# ==========================================
# QUESTION 2: Creating and using a tuple
# ==========================================

print("\nQUESTION 2: BORROWER DETAILS")

borrower = ("John Doe", "B1023", "2025-10-15")

print("Borrower details:", borrower)

# Attempt to modify one tuple element
try:
    borrower[0] = "Jane Doe"
except TypeError as error:
    print("Modification attempt:", error)
    print("Observation: Tuples cannot be modified after creation.")

# Display the number of fields
print("Number of borrower details:", len(borrower))

# Display each element using a loop
for detail in borrower:
    print(detail)


# ==========================================
# QUESTION 3: Tuple packing and unpacking
# ==========================================

print("\nQUESTION 3: BOOK INFORMATION")

# Tuple packing
book_info = ("The Alchemist", "Paulo Coelho", 1988)

# Tuple unpacking
title, author, publication_year = book_info

print("Title:", title)
print("Author:", author)
print("Publication year:", publication_year)


# ==========================================
# QUESTION 4: Indexing and slicing
# ==========================================

print("\nQUESTION 4: WEEKLY BORROWING STATISTICS")

borrowed_books = [23, 19, 31, 27, 22, 30, 25]

print("Original weekly records:", borrowed_books)

# Extract records from week 2 to week 5
weeks_two_to_five = borrowed_books[1:5]

# Replace week 1's value using indexing
borrowed_books[0] = 20

print("Records for weeks 2 to 5:", weeks_two_to_five)
print("Updated weekly records:", borrowed_books)
