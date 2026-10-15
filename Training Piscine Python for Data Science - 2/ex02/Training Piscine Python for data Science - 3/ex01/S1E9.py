from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract class for Game of Thrones characters"""

    def __init__(self, first_name, is_alive=True):
        """
        Initialize a Character

        Args:
            first_name: The character's first name
            is_alive: Whether the character is alive (default: True)
        """
        self.first_name = first_name
        self.is_alive = is_alive

    def __str__(self):
        """Return a string representation of the character"""
        return f"Character: {self.first_name}"

    @abstractmethod
    def die(self):
        """Abstract method to make the character die"""
        pass


class Stark(Character):
    """Stark class inheriting from Character"""

    def __str__(self):
        """Return a string representation of the Stark character"""
        return (f"This is {self.first_name} of House Stark")

    def die(self):
        """Make the Stark character die"""
        self.is_alive = False
