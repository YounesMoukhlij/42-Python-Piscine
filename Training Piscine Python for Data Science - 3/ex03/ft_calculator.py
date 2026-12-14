class calculator:
    """Calculator doing operations between a vector and a scalar."""

    def __init__(self, vector: list):
        """Initialize the calculator with a vector of numbers."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add the scalar to every element of the vector and print it."""
        self.vector = [float(x + object) for x in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply every element of the vector by the scalar and print it."""
        self.vector = [float(x * object) for x in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract the scalar from every element and print the vector."""
        self.vector = [float(x - object) for x in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide every element of the vector by the scalar and print it."""
        if object == 0:
            print("ZeroDivisionError: division by zero")
            return
        self.vector = [float(x / object) for x in self.vector]
        print(self.vector)
