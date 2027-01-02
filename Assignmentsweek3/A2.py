#Library Management System (OOP)
#Add/remove books, issue/return books.
class Library:
    def __init__(self):
        self.available = []
        self.issued = []

    def add_book(self, title):
        self.available.append(title)
        print(title, "added")

    def remove_book(self, title):
        if title in self.available:
            self.available.remove(title)
            print(title, "removed")
        else:
            print("Book not available to remove")

    def issue_book(self, title):
        if title in self.available:
            self.available.remove(title)
            self.issued.append(title)
            print(title, "issued")
        else:
            print("Book not available")

    def return_book(self, title):
        if title in self.issued:
            self.issued.remove(title)
            self.available.append(title)
            print(title, "returned")
        else:
            print("This book was not issued")

    def show_books(self):
        print("Available:", self.available)
        print("Issued:", self.issued)

lib = Library()#object
lib.add_book("Python Basics")
lib.add_book("Maths")
lib.show_books()
lib.issue_book("Python Basics")
lib.show_books()
lib.return_book("Python Basics")
lib.remove_book("Maths")
lib.issue_book("Physics")
lib.show_books()