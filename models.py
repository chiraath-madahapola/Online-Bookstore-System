import uuid
from typing import List, Dict, Any

class Book:
    def __init__(self, id: str, title: str, author: str, price: float, description: str):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.description = description

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "price": self.price,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Book':
        return cls(**data)


class Customer:
    def __init__(self, id: str, username: str, password: str, name: str):
        self.id = id
        self.username = username
        self.password = password
        self.name = name

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "username": self.username,
            "password": self.password,
            "name": self.name
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Customer':
        return cls(**data)


class OrderItem:
    def __init__(self, book: Book, quantity: int):
        self.book = book
        self.quantity = quantity

    def to_dict(self) -> Dict[str, Any]:
        return {
            "book": self.book.to_dict(),
            "quantity": self.quantity
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'OrderItem':
        return cls(Book.from_dict(data["book"]), data["quantity"])


class Order:
    def __init__(self, id: str, customer_id: str, items: List[OrderItem], total_price: float):
        self.id = id
        self.customer_id = customer_id
        self.items = items
        self.total_price = total_price

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "items": [item.to_dict() for item in self.items],
            "total_price": self.total_price
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Order':
        items = [OrderItem.from_dict(item) for item in data["items"]]
        return cls(data["id"], data["customer_id"], items, data["total_price"])


class Review:
    def __init__(self, id: str, book_id: str, customer_id: str, rating: int, comment: str):
        self.id = id
        self.book_id = book_id
        self.customer_id = customer_id
        self.rating = rating
        self.comment = comment

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "book_id": self.book_id,
            "customer_id": self.customer_id,
            "rating": self.rating,
            "comment": self.comment
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Review':
        return cls(**data)
