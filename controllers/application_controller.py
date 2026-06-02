import uuid
from models import Customer, OrderItem, Order, Review
from database import Database
from .catalogue import Catalogue

class ApplicationController:
    def __init__(self):
        self.db = Database()
        self.catalogue = Catalogue()
        self.current_user = None
        self.cart = []  # List of OrderItem

    def is_logged_in(self) -> bool:
        return self.current_user is not None

    def register(self, username, password, name) -> bool:
        customers_data = self.db.load_table('customers')
        for c in customers_data:
            if c['username'] == username:
                return False  # Username exists
        
        new_customer = Customer(
            id=str(uuid.uuid4()),
            username=username,
            password=password,
            name=name
        )
        customers_data.append(new_customer.to_dict())
        self.db.save_table('customers', customers_data)
        return True

    def login(self, username, password) -> bool:
        customers_data = self.db.load_table('customers')
        for c in customers_data:
            if c['username'] == username and c['password'] == password:
                self.current_user = Customer.from_dict(c)
                self.cart = []  # clear cart on login
                return True
        return False
        
    def logout(self):
        self.current_user = None
        self.cart = []

    def search_catalogue(self, query: str):
        return self.catalogue.search_books(query)

    def get_all_books(self):
        return self.catalogue.get_all_books()
        
    def get_book_by_id(self, book_id: str):
        return self.catalogue.get_book_by_id(book_id)

    def add_to_cart(self, book, quantity: int) -> bool:
        books_data = self.db.load_table('books')
        db_book = next((b for b in books_data if b['id'] == book.id), None)
        if not db_book:
            return False
        available_stock = db_book.get('stock', 10)
        
        existing_qty = sum(item.quantity for item in self.cart if item.book.id == book.id)
        if existing_qty + quantity > available_stock:
            return False
            
        for item in self.cart:
            if item.book.id == book.id:
                item.quantity += quantity
                return True
        self.cart.append(OrderItem(book, quantity))
        return True
        
    def update_cart_quantity(self, index: int, new_quantity: int) -> bool:
        if 0 <= index < len(self.cart):
            if new_quantity == 0:
                self.cart.pop(index)
                return True
            else:
                book = self.cart[index].book
                books_data = self.db.load_table('books')
                db_book = next((b for b in books_data if b['id'] == book.id), None)
                if not db_book:
                    return False
                available_stock = db_book.get('stock', 10)
                if new_quantity > available_stock:
                    return False
                self.cart[index].quantity = new_quantity
                return True
        return False

    def checkout(self) -> Order:
        if not self.current_user or not self.cart:
            return None
            
        books_data = self.db.load_table('books')
        books_lookup = {b['id']: b for b in books_data}
        
        for item in self.cart:
            if item.book.id not in books_lookup:
                return None
            available_stock = books_lookup[item.book.id].get('stock', 10)
            if item.quantity > available_stock:
                return None
                
        for item in self.cart:
            books_lookup[item.book.id]['stock'] = books_lookup[item.book.id].get('stock', 10) - item.quantity
            
        self.db.save_table('books', books_data)
            
        total_price = sum(item.book.price * item.quantity for item in self.cart)
        order = Order(
            id=str(uuid.uuid4()),
            customer_id=self.current_user.id,
            items=self.cart,
            total_price=total_price
        )
        
        orders_data = self.db.load_table('orders')
        orders_data.append(order.to_dict())
        self.db.save_table('orders', orders_data)
        
        self.cart = []  # empty cart after checkout
        return order

    def log_goods_received(self, book_id: str, quantity: int) -> bool:
        if quantity <= 0:
            return False
        books_data = self.db.load_table('books')
        for b in books_data:
            if b['id'] == book_id:
                b['stock'] = b.get('stock', 10) + quantity
                self.db.save_table('books', books_data)
                return True
        return False

    def add_review(self, book_id: str, rating: int, comment: str) -> bool:
        if not self.current_user:
            return False
            
        review = Review(
            id=str(uuid.uuid4()),
            book_id=book_id,
            customer_id=self.current_user.id,
            rating=rating,
            comment=comment
        )
        
        reviews_data = self.db.load_table('reviews')
        reviews_data.append(review.to_dict())
        self.db.save_table('reviews', reviews_data)
        return True

    def get_reviews(self, book_id: str):
        return self.catalogue.get_reviews_for_book(book_id)
