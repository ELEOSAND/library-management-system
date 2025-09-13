import pickle
import os
from book import Book
from user import Student, Teacher
from library import Library

def load_users(filename = 'users.pkl'):
    """
    -Function that loads user data from a pickle file. If the file doesn't exist,
    it creates a default set of users (students and teachers), saves
    them to the file, and returns the user dictionary.
    -Args:
        filename (str): Pickle file name.
    -Returns:
        dict: A dictionary of user objects (Student or Teacher) with names as keys.
    """
    if os.path.exists(filename):
        with open(filename, 'rb') as f:
            return pickle.load(f)
    users = {
        "Justin": Student("Justin", "0702", "12th"),
        "Monse": Student("Monse", "0321", "4th"),
        "Milvia": Teacher("Milvia", "0726", "Math"),
        "Aroldo": Teacher("Aroldo", "0908", "Science")
    }
    save_users(users, filename)
    return users

def save_users(users, filename = 'users.pkl'):
    """
    -Function that saves the user data to a pickle file.
    -Args:
        users (dict): A dictionary of user objects.
        filename (str):.Pickle file name.
    -Returns:
        None
    """
    with open(filename, 'wb') as f:
        pickle.dump(users, f)

def add_user(name,user_id,role = 'student', extra = None):
    """
    -Function that adds a new user to the system and saves the updated user database.
    -Args:
        name (str): Name of the user.
        user_id (str): User's (4-digit) ID.
        role (str): Type of user - 'student' or 'teacher'. Default is 'student'.
        extra (str, optional): Grade level for students or subject for teachers. If not provided, defaults to 'Unknown'.
    -Returns:
        None
    """
    users = load_users()
    if name in users:
        print("User already in database")
        return
    if role == 'student':
        user = Student(name, user_id, grade_level = extra or 'Unknown')
    elif role == 'teacher':
        user = Teacher(name,user_id, subject = extra or 'Unknown')
    else:
        print("Invalid role.")
        return

    users[name] = user
    save_users(users)
    print(f"{user.name} added")


def setup_library(filename="library.pkl"):
    """
    -Function that loads the library from a saved pickle file if it exists.
        If not, initializes the library with default books and saves it.
    -Args:
        filename (str): Pickle file name.
    -Returns:
        Library: A Library object with books loaded from file or default values.
    """
    library = Library()

    if os.path.exists(filename):
        with open(filename, "rb") as file:
            library.books = pickle.load(file)
    else:
        library.add_book(Book("1984", "George Orwell", "12345"))
        library.add_book(Book("To Kill a Mockingbird", "Harper Lee", "23456"))
        library.add_book(Book("The Great Gatsby", "F. Scott Fitzgerald", "34567"))
        save_library(library, filename)

    return library

def save_library(library, filename="library.pkl"):
    """
    -Saves the list of books from the library object into a pickle file.
    -Args:
        library (Library): The Library class.
        filename (str): Pickle file name.'.
    -Returns:
        None
    """
    with open(filename, "wb") as file:
        pickle.dump(library.books, file)