from typing import Dict, Any

class Book:
    def __init__(self, id: str, title: str, author: str, price: float, description: str, stock: int = 10, low_stock_threshold: int = 5):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.description = description
        self.stock = stock
        self.low_stock_threshold = low_stock_threshold

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "price": self.price,
            "description": self.description,
            "stock": self.stock,
            "low_stock_threshold": self.low_stock_threshold
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Book':
        return cls(
            id=data["id"],
            title=data["title"],
            author=data["author"],
            price=data["price"],
            description=data["description"],
            stock=data.get("stock", 10),
            low_stock_threshold=data.get("low_stock_threshold", 5)
        )
