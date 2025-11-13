from datetime import datetime, timedelta
from .book import Book
from .borrower import Borrower

class Library:
    def __init__(self):
        self.books = []
        self.borrowers = []

    def find_book_by_isbn(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def add_book(self, book):
        if self.find_book_by_isbn(book.isbn):
            print(f"Book with ISBN {book.isbn} already exists.")
            return False
        self.books.append(book)
        return True

    def update_book(self, isbn, title=None, author=None, genre=None, new_total_quantity=None):
        book = self.find_book_by_isbn(isbn)
        if not book:
            print("Book not found")
            return False
        book.update_info(title, author, genre)
        if new_total_quantity is not None:
            try:
                book.update_quantity(new_total_quantity)
            except ValueError as e:
                print("Quantity update failed:", e)
                return False
        return True

    def remove_book(self, isbn):
        book = self.find_book_by_isbn(isbn)
        if not book:
            print("Book not found")
            return False
        borrowed = book.total_quantity - book.available
        if borrowed > 0:
            print(f"Cannot remove book; {borrowed} copies are currently borrowed.")
            return False
        self.books.remove(book)
        return True

    def find_borrower_by_id(self, membership_id):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                return borrower
        return None

    def add_borrower(self, borrower):
        if self.find_borrower_by_id(borrower.membership_id):
            print(f"Borrower with ID {borrower.membership_id} already exists.")
            return False
        self.borrowers.append(borrower)
        return True

    def update_borrower_contact(self, membership_id, new_contact):
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            print("Borrower not found")
            return False
        borrower.update_contact(new_contact)
        return True

    def remove_borrower(self, membership_id):
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            print("Borrower not found")
            return False
        if borrower.borrowed_books:
            print("Cannot remove borrower with borrowed books.")
            return False
        self.borrowers.remove(borrower)
        return True

    def borrow_book(self, membership_id, isbn, loan_days=14):
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            print("Borrower not found")
            return False
        book = self.find_book_by_isbn(isbn)
        if not book:
            print("Book not found")
            return False
        if book.available <= 0:
            print("No copies available")
            return False
        book.available -= 1
        due_date = datetime.now() + timedelta(days=loan_days)
        borrower.borrow(isbn, due_date)
        print(f"Book borrowed successfully. Due date: {due_date.date()}")
        return True

    def return_book(self, membership_id, isbn):
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            print("Borrower not found")
            return False
        if not borrower.has_borrowed(isbn):
            print("This borrower did not borrow this book")
            return False
        book = self.find_book_by_isbn(isbn)
        if not book:
            print("Returned book is not in catalog; accepting return but not increasing availability.")
            borrower.return_book(isbn)
            return True
        borrower.return_book(isbn)
        book.available += 1
        print("Book returned successfully")
        return True

    def search_books(self, key, query):
        q = query.lower()
        results = []
        for book in self.books:
            if key == 'title' and q in book.title.lower():
                results.append(book)
            elif key == 'author' and q in book.author.lower():
                results.append(book)
            elif key == 'genre' and q in book.genre.lower():
                results.append(book)
        return results

    def list_books(self):
        if not self.books:
            print("No books in library")
            return
        for b in self.books:
            print(b)

    def list_borrowers(self):
        if not self.borrowers:
            print("No borrowers registered")
            return
        for br in self.borrowers:
            print(br)
