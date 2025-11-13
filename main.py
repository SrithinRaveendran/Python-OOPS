from src.library import Library
from src.book import Book
from src.borrower import Borrower

def main():
    lib = Library()
    while True:
        print("\nLibrary Menu:\n1. Add Book\n2. Update Book\n3. Remove Book\n4. List Books\n5. Search Books\n6. Add Borrower\n7. Update Borrower Contact\n8. Remove Borrower\n9. List Borrowers\n10. Borrow Book\n11. Return Book\n12. Exit")
        choice = input("Enter choice: ").strip()
        if choice == '1':
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            genre = input("Genre: ")
            qty = int(input("Total quantity: "))
            lib.add_book(Book(title, author, isbn, genre, qty))
        elif choice == '2':
            isbn = input("ISBN: ")
            title = input("New title (optional): ") or None
            author = input("New author (optional): ") or None
            genre = input("New genre (optional): ") or None
            qty_in = input("New quantity (optional): ")
            new_qty = int(qty_in) if qty_in else None
            lib.update_book(isbn, title, author, genre, new_qty)
        elif choice == '3':
            lib.remove_book(input("ISBN to remove: "))
        elif choice == '4':
            lib.list_books()
        elif choice == '5':
            key = input("Search by title/author/genre: ").lower()
            query = input("Enter search query: ")
            for book in lib.search_books(key, query):
                print(book)
        elif choice == '6':
            name = input("Name: ")
            contact = input("Contact: ")
            mid = input("Membership ID: ")
            lib.add_borrower(Borrower(name, contact, mid))
        elif choice == '7':
            mid = input("Membership ID: ")
            newc = input("New contact: ")
            lib.update_borrower_contact(mid, newc)
        elif choice == '8':
            lib.remove_borrower(input("Membership ID to remove: "))
        elif choice == '9':
            lib.list_borrowers()
        elif choice == '10':
            mid = input("Membership ID: ")
            isbn = input("ISBN to borrow: ")
            lib.borrow_book(mid, isbn)
        elif choice == '11':
            mid = input("Membership ID: ")
            isbn = input("ISBN to return: ")
            lib.return_book(mid, isbn)
        elif choice == '12':
            break
        else:
            print("Invalid choice")

if __name__ == '__main__':
    main()