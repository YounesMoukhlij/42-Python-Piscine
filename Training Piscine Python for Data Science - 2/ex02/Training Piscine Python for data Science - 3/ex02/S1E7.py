from S1E9 import Character


class Baratheon(Character):
    """Baratheon family class"""
    
    family_name = "Baratheon"
    eyes = "brown"
    hairs = "dark"
    
    def __init__(self, first_name, is_alive=True):
        """Initialize a Baratheon character"""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"
    
    def __str__(self):
        """Return string representation"""
        return f"{self.first_name} of Vector(<Baratheon>, 'brown', 'dark')"
    
    def __repr__(self):
        """Return repr of the character"""
        return f"Vector(<Baratheon>, 'brown', 'dark')"
    
    def die(self):
        """Make the character die"""
        self.is_alive = False


class Lannister(Character):
    """Lannister family class"""
    
    family_name = "Lannister"
    eyes = "blue"
    hairs = "light"
    
    def __init__(self, first_name, is_alive=True):
        """Initialize a Lannister character"""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"
    
    def __str__(self):
        """Return string representation"""
        return f"{self.first_name} of Vector(<Lannister>, 'blue', 'light')"
    
    def __repr__(self):
        """Return repr of the character"""
        return f"Vector(<Lannister>, 'blue', 'light')"
    
    def die(self):
        """Make the character die"""
        self.is_alive = False
    
    @classmethod
    def create_lannister(cls, first_name, is_alive=True):
        """Class method to create a Lannister character"""
        return cls(first_name, is_alive)
