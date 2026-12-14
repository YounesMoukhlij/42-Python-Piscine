def square(x: int | float) -> int | float:
    """Return the square of x"""
    return x * x


def pow(x: int | float) -> int | float:
    """Return x raised to the power of x"""
    return x ** x


def outer(x: int | float, function) -> object:
    """
    Returns an object (closure) that when called returns the result
    of the function applied to an incrementing counter starting at x
    """
    count = x

    def inner() -> float:
        nonlocal count
        print(f"Current count: {count}")
        result = function(count)
        count = result
        return result
    return inner
