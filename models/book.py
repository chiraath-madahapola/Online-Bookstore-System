from typing import Dict, Any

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
