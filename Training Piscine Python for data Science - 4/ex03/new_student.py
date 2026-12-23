import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Return a random id of 15 lowercase letters."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A student, with a login and an id generated automatically."""
    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False)

    def __post_init__(self):
        """Build the login and generate the id of the student."""
        self.login = self.name[:1].upper() + self.surname
        self.id = generate_id()
