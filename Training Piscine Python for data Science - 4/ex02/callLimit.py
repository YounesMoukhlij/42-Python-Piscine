def callLimit(limit: int):
    """
    Decorator that limits the number of times a function can be called
    
    Args:
        limit: Maximum number of times the function can be called
    
    Returns:
        A decorator function that wraps the target function
    """
    def decorator(func):
        count = [0]
        
        def limit_function(*args, **kwargs):
            if count[0] < limit:
                count[0] += 1
                return func(*args, **kwargs)
            else:
                print(f"Error: <function {func.__name__} at {hex(id(func))}> call too many times")
        
        return limit_function
    
    return decorator
