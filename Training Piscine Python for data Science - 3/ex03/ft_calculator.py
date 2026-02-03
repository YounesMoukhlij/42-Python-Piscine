class calculator:
    """Calculator class for vector-scalar operations"""
    
    def __init__(self, vector):
        """
        Initialize the calculator with a vector
        
        Args:
            vector: A list or tuple of numbers
        """
        self.vector = vector
    
    def __str__(self):
        """Return string representation of the vector"""
        return str(self.vector)
    
    def __add__(self, object) -> None:
        """
        Add a scalar to each element of the vector
        
        Args:
            object: A scalar value to add
        """
        self.vector = [x + object for x in self.vector]
    
    def __mul__(self, object) -> None:
        """
        Multiply each element of the vector by a scalar
        
        Args:
            object: A scalar value to multiply
        """
        self.vector = [x * object for x in self.vector]
    
    def __sub__(self, object) -> None:
        """
        Subtract a scalar from each element of the vector
        
        Args:
            object: A scalar value to subtract
        """
        self.vector = [x - object for x in self.vector]
    
    def __truediv__(self, object) -> None:
        """
        Divide each element of the vector by a scalar
        
        Args:
            object: A scalar value to divide by (no error handling for division by 0)
        """
        self.vector = [x / object for x in self.vector]
