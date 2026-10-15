from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """King class that inherits from both Baratheon and Lannister using C3 linearization"""
    
    def __init__(self, first_name, is_alive=True):
        """Initialize a King character with Baratheon attributes first"""
        super().__init__(first_name, is_alive)
    
    def __str__(self):
        """Return string representation"""
        return f"{self.first_name} of Vector(<{self.first_name}>, '{self.eyes}', '{self.hairs}')"
    
    def __repr__(self):
        """Return repr of the character"""
        return f"{self.first_name} of Vector(<{self.first_name}>, '{self.eyes}', '{self.hairs}')"
    
    def get_eyes(self):
        """Get the current eye color"""
        return self.eyes
    
    def set_eyes(self, eyes):
        """Set the eye color"""
        self.eyes = eyes
    
    def get_hairs(self):
        """Get the current hair color"""
        return self.hairs
    
    def set_hairs(self, hairs):
        """Set the hair color"""
        self.hairs = hairs
