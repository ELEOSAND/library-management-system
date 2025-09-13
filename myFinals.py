
from book import Book
import json
import time
from user import Librarian

def borrow_book_by_isbn(library, user, isbn):
    """
    -Function for user to borrow a book from library by ISBN input
    -Args:
        library (Library): The library class.
        user (User): The user object.
        isbn (str): The ISBN to search for.
    -Returns:
        None
    """
    for book in library.books:
        if isbn.lower() == book.isbn.lower():
            user.borrow_book(book)
            return
    print("Book not found")


def return_book_by_either(library, user, input_value):
    """
    Function for user to return a book from the library by ISBN or title input.

    Args:
        library (Library): The library class.
        user (User): The user object.
        input_value (str): The title or ISBN of the book to return.
    Returns:
        None
    """
    for book in user.borrowed_books:
        if input_value == book.isbn:
            user.return_book(book, library)
            print(f"'{book.title}' returned successfully.")
            return

    for book in user.borrowed_books:
        if input_value.lower() == book.title.lower():
            user.return_book(book, library)
            print(f"'{book.title}' returned successfully.")
            return

    print("Book not found in user's borrowed books.")



def search_book_by_either(library, input_value):
    """
    -Search for book in library by ISBN or title input.
    -Args:
        library (Library): The library class.
        input_value (str): The title or ISBN of the book to search.
    -Returns:
        None: Prints the book if found, otherwise prints a not found message.
    """
    if len(input_value) == 5:
        for book in library.books:
            if input_value == book.isbn:
                print(book)
                return
        print("Book not found by ISBN.")
    else:
        for book in library.books:
            if input_value.lower() in book.title.lower():
                print(book)
                return
        print("Book not found by title.")


def view_database(users):
    """
    -Displays all users in the database and their borrowed books.
    -Args:
        users (dict): A dictionary of user objects with their names as keys.
    -Returns:
        None
    """
    if not users:
        print("No users in database")
        return
    print("\nDatabase:")
    for name,user in users.items():
        print(f"\nUser: {user.name}")
        print(f"ID: {user.user_id}")
        if user.borrowed_books:
            for book in user.borrowed_books:
                print(book)
        else:
            print("No books borrowed")


def librarian_add_book(library):
    """
    -Allows the librarian to add a new book to the library database.
        Prompts the librarian to enter the book's title, ISBN, and author.
        Displays the details for confirmation before adding the book.
    -Args:
        library (Library): The library class.
    -Returns:
        None
    """
    print("Add a book to the library\n")

    book_title = input("Enter book title: ").strip()
    book_isbn = input("Enter book ISBN: ").strip()
    book_author = input("Enter book author: ").strip()

    print("\n--- Book details ---")
    print(f"Title: {book_title}, ISBN: {book_isbn}, Author: {book_author}")

    choice = input("Are these details correct? (Y/N): ").strip().lower()

    if choice == "y":
        new_book = Book(book_title, book_author, book_isbn)
        library.add_book(new_book)
        print("Book added successfully.")
    else:
        print("Book not added. Please re-enter details if needed.")


def librarian_remove_book(library):
    """
    -Allows the librarian to remove a book from the library database.
        The librarian can choose to remove a book either by its title or ISBN.
        If the book is found in the library's collection, it is removed.
    -Args:
        library (Library): The library class.
    Returns:
        None
    """
    print("Remove a book from the library\n")
    print("1. Remove book by title")
    print("2. Remove book by ISBN")
    choice = input("Enter choice (1/2): ").strip()

    if choice == "1":
        book_title = input("Enter book title: ").strip()
        for book in library.books:
            if book_title.lower() == book.title.lower():
                library.remove_book(book)
                print("Book removed successfully.")
                return
        print("Book not found.")

    elif choice == "2":
        book_isbn = input("Enter book ISBN: ").strip()
        for book in library.books:
            if book_isbn == book.isbn:
                library.remove_book(book)
                print("Book removed successfully.")
                return
        print("Book not found.")

    else:
        print("Invalid choice.")

def verify_user(users):
    """
    -Verifies a user's identity by checking their name and ID in the user database.
        Prompts the librarian to enter the user's name and ID.
        If the name exists in the user database and the ID matches, it returns the user object.
        Otherwise, it prints an error message and returns None.
    -Args:
        users (dict): A dictionary of user objects with names as keys.
    -Returns:
        User: The verified user object if credentials match.
        None: If verification fails.
    """
    name = input("Enter name of user: ").strip()
    if name in users:
        user = users[name]
        user_id = input("Enter user ID: ").strip()

        if user_id == user.user_id:
            return user
        else:
            print("Incorrect ID.")
    else:
        print("User not found.")

    return None

def load_librarian_credentials(filename = 'admin.json'):
    """
    -Loads librarian login credentials from a JSON file.
        This function opens the JSON file and reads the username-password pairs
    -Args:
        filename (str): JSON file path
    -Returns:
        dict: A dictionary where keys are usernames and values are passwords.
    """
    with open(filename) as file:
        data = json.load(file)
        return data


def log_in():
    """
    -Function that prompts the librarian to log in using credentials from a JSON file.
        This function verifies the librarian's username and password with up to
        3 allowed attempts. If the credentials are correct, it returns a
        Librarian object. Otherwise, access is denied.
    -Returns:
        Librarian or None: A Librarian object if login is successful,
        otherwise None after 3 failed attempts.
    """
    credentials = load_librarian_credentials()
    attempts = 3

    while attempts > 0:
        user_name = input("Enter Username: ").strip()

        if user_name in credentials:
            user_pass = input("Enter Password: ").strip()
            if user_pass == credentials[user_name]:
                print("Logging in", end="")
                for _ in range(3):
                    time.sleep(0.5)
                    print(".", end="")
                print("\nAccess granted! Welcome, Librarian.")
                return Librarian(user_name, user_pass)
            else:
                attempts -= 1
                print(f"Invalid credentials. Attempts remaining: {attempts}\n")
        else:
            attempts -= 1
            print(f"Invalid credentials. Attempts remaining: {attempts}\n")
    print("Too many failed attempts. Access denied.")
    return None


