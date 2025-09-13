# Library Management System (Python)

A simple console-based Library Management System built in Python for my final class project.  
It allows adding, removing, searching, and borrowing/returning books, with basic admin login functionality.

## Features
- Add, remove, and list books
- Borrow and return books
- Search books by title
- Admin login (with credentials stored in JSON)

## File Overview
- **book.py** – Defines the `Book` class and its methods (borrow, return, status).
- **library.py** – Defines the `Library` class for managing the collection.
- **admin.json** – Stores admin usernames and passwords.

## How to Run
Make sure you have Python 3 installed, then run:

```bash
python library.py
```

## Example Output
```
Library Catalog:
- The Great Gatsby by F. Scott Fitzgerald (ISBN: 12345) - Available
```

## Author
Erick Sandoval
