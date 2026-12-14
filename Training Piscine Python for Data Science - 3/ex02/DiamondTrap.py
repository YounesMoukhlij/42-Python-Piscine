from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Representing the King, heir of the Baratheon and Lannister."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize a King with the Baratheon traits."""
        super().__init__(first_name, is_alive)

    @property
    def eyes(self):
        """The King's eye color."""
        return self.__dict__["eyes"]

    @eyes.setter
    def eyes(self, color: str):
        """Set the King's eye color."""
        self.__dict__["eyes"] = color

    @property
    def hairs(self):
        """The King's hair color."""
        return self.__dict__["hairs"]

    @hairs.setter
    def hairs(self, color: str):
        """Set the King's hair color."""
        self.__dict__["hairs"] = color

    def set_eyes(self, color: str):
        """Change the King's eye color."""
        self.eyes = color

    def get_eyes(self):
        """Return the King's eye color."""
        return self.eyes

    def set_hairs(self, color: str):
        """Change the King's hair color."""
        self.hairs = color

    def get_hairs(self):
        """Return the King's hair color."""
        return self.hairs
