class Library:
    def __init__(self):
        self.books=[]
    def add_books(self, books):
        self.books.append(books)
        print(books, "Added")
    def remove_books(self, books):
        if books in self.books:
            self.books.remove(books)
            print(books, "removed")
        else:
            print("Book not found")
    def show_books(self):
        print("Books in Library:", self.books)
lib = Library()
lib.add_books("Python")
lib.add_books("JAVA")
lib.show_books()
lib.remove_books("JAVA")
lib.show_books()