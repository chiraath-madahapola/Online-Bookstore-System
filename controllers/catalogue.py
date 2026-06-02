from models import Book, Review
from database import Database

class Catalogue:
    def __init__(self):
        self.db = Database()

    def get_all_books(self):
        data = self.db.load_table('books')
        return [Book.from_dict(b) for b in data]

    def search_books(self, query: str):
        query = query.lower()
        books = self.get_all_books()
        return [
            b for b in books 
            if query in b.title.lower() or query in b.author.lower()
        ]
    
    def get_book_by_id(self, book_id: str):
        books = self.get_all_books()
        for b in books:
            if b.id == book_id:
                return b
        return None

    def get_reviews_for_book(self, book_id: str):
        data = self.db.load_table('reviews')
        reviews = [Review.from_dict(r) for r in data]
        return [r for r in reviews if r.book_id == book_id]
