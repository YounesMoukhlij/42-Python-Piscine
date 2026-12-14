def callLimit(limit: int):
    """
    Decorator that limits the number of times a function can be called

    Args:
        limit: Maximum number of times the function can be called

    Returns:
        A decorator function that wraps the target function
    """
    count = 0

    def callLimiter(function):
        def limit_function(*args: any, **kwargs: any):
            nonlocal count
            if count < limit:
                count += 1
                return function(*args, **kwargs)
            else:
                print(f"Error: <functiontion {function.__name__} at "
                      f"{hex(id(function))}> called too many times")
        return limit_function
    return callLimiter
