"""Library management: books can be added, borrowed, returned and listed."""


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.title} by {self.author} [{status}]"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        """Add a new book to the library."""
        self.books.append(Book(title, author))

    def find_book(self, title):
        """Return the book with this title, or None."""
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, title):
        """Borrow a book and return a message."""
        book = self.find_book(title)
        if book is None:
            return "Book not found."
        if book.is_borrowed:
            return "Book is already borrowed."
        book.is_borrowed = True
        return f"You borrowed {book.title}."

    def return_book(self, title):
        """Return a book and return a message."""
        book = self.find_book(title)
        if book is None:
            return "Book not found."
        if not book.is_borrowed:
            return "That book was not borrowed."
        book.is_borrowed = False
        return f"You returned {book.title}."

    def list_books(self):
        """Return all books as a list of text lines."""
        return [str(book) for book in self.books]


def main():
    library = Library()
    library.add_book("Python Basics", "Imran Khan")
    library.add_book("Data Science 101", "Muskan")

    while True:
        print("\n1. Add book")
        print("2. Borrow book")
        print("3. Return book")
        print("4. List books")
        print("5. Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            if not title or not author:
                print("Title and author cannot be empty.")
                continue
            library.add_book(title, author)
            print("Book added.")
        elif choice == "2":
            print(library.borrow_book(input("Title: ").strip()))
        elif choice == "3":
            print(library.return_book(input("Title: ").strip()))
        elif choice == "4":
            for line in library.list_books():
                print(line)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()