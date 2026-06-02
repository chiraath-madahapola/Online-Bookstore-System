import json
import os
from threading import Lock

class Database:
    """
    Singleton Database class that handles saving and loading from JSON files.
    """
    _instance = None
    _lock = Lock()

    def __new__(cls, *args, **kwargs):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(Database, cls).__new__(cls)
                cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        self.data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data'))
        os.makedirs(self.data_dir, exist_ok=True)
        self.files = {
            'books': os.path.join(self.data_dir, 'books.json'),
            'customers': os.path.join(self.data_dir, 'customers.json'),
            'orders': os.path.join(self.data_dir, 'orders.json'),
            'reviews': os.path.join(self.data_dir, 'reviews.json')
        }
        self._ensure_files()

    def _ensure_files(self):
        for name, filepath in self.files.items():
            if not os.path.exists(filepath):
                with open(filepath, 'w') as f:
                    if name == 'books':
                        initial_books = [
                            {
                                "id": "b1",
                                "title": "The Great Gatsby",
                                "author": "F. Scott Fitzgerald",
                                "price": 10.99,
                                "description": "A classic novel of the Jazz Age.",
                                "stock": 10,
                                "low_stock_threshold": 5
                            },
                            {
                                "id": "b2",
                                "title": "1984",
                                "author": "George Orwell",
                                "price": 8.99,
                                "description": "Dystopian sci-fi masterpiece.",
                                "stock": 10,
                                "low_stock_threshold": 5
                            },
                            {
                                "id": "b3",
                                "title": "To Kill a Mockingbird",
                                "author": "Harper Lee",
                                "price": 12.50,
                                "description": "A classic of modern American literature.",
                                "stock": 10,
                                "low_stock_threshold": 5
                            },
                            {
                                "id": "b4",
                                "title": "Python Crash Course",
                                "author": "Eric Matthes",
                                "price": 25.00,
                                "description": "A hands-on, project-based introduction to programming.",
                                "stock": 10,
                                "low_stock_threshold": 5
                            }
                        ]
                        json.dump(initial_books, f, indent=4)
                    else:
                        json.dump([], f)

    def load_table(self, table_name: str) -> list:
        filepath = self.files.get(table_name)
        if not filepath:
            return []
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save_table(self, table_name: str, data: list):
        filepath = self.files.get(table_name)
        if filepath:
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=4)
