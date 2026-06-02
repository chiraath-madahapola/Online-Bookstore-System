from typing import Dict, Any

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
