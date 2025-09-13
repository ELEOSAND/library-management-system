
def borrow_book_by_title(library, user, title):
    """Borrow a book by its title if available."""
    for book in library.books:
        if title.lower() in book.title.lower():
            user.borrow_book(book)
            return
    print("Book not available")

def return_book_by_title(user, title):
    """Return a book by title if the user has it."""
    for book in user.borrowed_books:
        if title.lower() == book.title.lower():
            user.return_book(book)
            return

    print("User doesn't have the book")


def list_available_books(library):
    """Print only the books that are currently available."""
    available = [book for book in library.books if book.is_available]

    if not available:
        print("No available books")
    else:
        print("Available books:")

        for book in available:
            print(book)


def list_user_borrowed_books(user):
    """List books currently borrowed by a user."""
    if not user.borrowed_books:
        print("No borrowed books")
    else:
        print("User borrowed books:")
        for book in user.borrowed_books:
            print(book)


def search_books(library, keyword):
    """Search books by keyword in title or author."""
    caught = False
    for book in library.books:
        if book.title.lower() == keyword.lower() or book.author.lower() == keyword.lower():
            print(book)
            caught = True
    if not caught:
        print("No match")

