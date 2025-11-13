
class Book:
    def __init__(self, title, author, isbn, genre, quantity):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.total_quantity = quantity
        self.available = quantity

    def update_info(self, title=None, author=None, genre=None):
        if title:
            self.title = title
        if author:
            self.author = author
        if genre:
            self.genre = genre

    def update_quantity(self, new_total):
        if new_total < 0:
            raise ValueError("Quantity cannot be negative")
        borrowed = self.total_quantity - self.available
        if new_total < borrowed:
            raise ValueError(f"Cannot set total to {new_total} because {borrowed} copies are borrowed")
        diff = new_total - self.total_quantity
        self.total_quantity = new_total
        self.available += diff

    def is_available(self):
        return self.available > 0

    def __str__(self):
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | Genre: {self.genre} | Available: {self.available}/{self.total_quantity}"


