# Exercise 11: Library and books
# Make a class Book with title , author and issued (False at first), and a __str__()
# that shows Title by Author (Available) or (Issued) . Make a class Library that
# holds a list of books. Add add_book() , issue(title) and show() . issue() must handle
# a book that is already issued and a book that isn’t found.


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.issued = False
    def __str__(self):
        status = "Issued" if self.issued else "Available"
        return f"{self.title} by {self.author} ({status})"

class Library:
    def __init__(self, name):
        self.name = name
        self.books = [] 
    def add_book(self, book):
        self.books.append(book)
    def issue(self, title):
        for book in self.books:
            if book.title == title:
                    if book.issued:
                        print(f"{title} is already issued")
                    else:
                        book.issued = True
                        print(f"{title} issued")
                        return
            print(f"{title} not found")
    def show(self):
        print(f"--- {self.name} ---")
        for book in self.books:
            print(book) 

b1 = Book("Python Basics", "Ali Raza")
b2 = Book("Web with Django", "Sara Khan")

lib = Library("City Library")
lib.add_book(b1)
lib.add_book(b2)

lib.issue("Python Basics")
lib.issue("Python Basics")
lib.issue("Flutter Guide")
lib.show()
