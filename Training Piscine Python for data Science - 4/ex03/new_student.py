import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generate a random 10-character ID"""
    return "".join(random.choices(string.ascii_lowercase, k=10))


@dataclass
class Student:
    """Student dataclass with name, surname, and auto-generated login and id"""
    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False)
    
    def __post_init__(self):
        """Initialize login and id after dataclass initialization"""
        self.login = f"{self.name}.{self.surname}"
        self.id = generate_id()
