import library
class User:
  def __init__(self, name, user_id):
    self.name = name
    self.user_id = user_id
    self.borrowed_books = []

  def borrow_book(self,book):
    if book.borrow():
      self.borrowed_books.append(book)
      print(f"{self.name} borrowed '{book.title}'")
    else:
       print(f"'{book.title}' is currently unavailable.")

  def return_book(self, book, library):
    for b in self.borrowed_books:
      if b.isbn == book.isbn:
        b.return_book()
        self.borrowed_books.remove(b)

        for lib_book in library.books:
          if lib_book.isbn == b.isbn:
            lib_book.is_available = True

        print(f"{self.name} returned '{b.title}'")
        return
    print(f"{self.name} did not borrow '{book.title}'")

  def list_books(self):
    if len(self.borrowed_books) > 0:
      print(f"{self.name} borrowed books:")
      for book in self.borrowed_books:
        print(book)
    else:
      print(f"{self.name} has no borrowed books.")

  def __str__(self):
    return f"{self.name} (ID: {self.user_id})"

class Student(User):
  def __init__(self,name, user_id, grade_level):
    super().__init__(name, user_id)
    self.grade_level = grade_level

class Teacher(User):
  def __init__(self, name, user_id, subject):
    super().__init__(name, user_id)
    self.subject = subject

class Librarian(User):
  def __init__(self, name, user_id):
    super().__init__(name, user_id)