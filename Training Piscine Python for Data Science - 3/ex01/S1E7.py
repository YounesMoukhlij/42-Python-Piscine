from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize a Baratheon with the family traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def die(self):
        """Set the Baratheon's is_alive state to False."""
        self.is_alive = False

    def __str__(self):
        """Return a readable string describing the Baratheon."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self):
        """Return the official string representation of the Baratheon."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize a Lannister with the family traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def die(self):
        """Set the Lannister's is_alive state to False."""
        self.is_alive = False

    def __str__(self):
        """Return a readable string describing the Lannister."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self):
        """Return the official string representation of the Lannister."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """Create and return a new Lannister."""
        return cls(first_name, is_alive)
