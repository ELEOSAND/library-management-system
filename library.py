class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added to library")

    def list_books(self):
        if not self.books:
            print("No books in the library")
        else:
            print("Library Catalog:")
            for book in self.books:
                print(f"- {book}")

    def find_book_by_title(self, title):
        for book in self.books:
            if title.lower() in book.title.lower():
                return book
        print("No such book exists")
        return None

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(f"Book '{book.title}' removed from the library.")
        else:
            print("Book not found in the library.")
