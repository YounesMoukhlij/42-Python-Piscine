def square(x: int | float) -> int | float:
    """Return the square of x."""
    return x * x


def pow(x: int | float) -> int | float:
    """Return x raised to the power of itself."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return a function that, on each call, applies function to the
    previous result (starting from x) and returns the new result."""
    count = 0

    def inner() -> float:
        """Apply function to the last result and return it."""
        nonlocal count, x
        x = function(x)
        count += 1
        return x
    return inner
