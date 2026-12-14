from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class representing a character."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize a character with a first name and a living state."""
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        """Change the character's health state from alive to dead."""
        pass


class Stark(Character):
    """Character from the House Stark."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize a Stark with a first name and a living state."""
        super().__init__(first_name, is_alive)

    def die(self):
        """Set the Stark's is_alive state to False."""
        self.is_alive = False
