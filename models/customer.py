from typing import Dict, Any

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
