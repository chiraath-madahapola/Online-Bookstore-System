from typing import List, Dict, Any
from .book import Book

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
