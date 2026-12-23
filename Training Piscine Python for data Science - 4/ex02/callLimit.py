from typing import Any


def callLimit(limit: int):
    """Return a decorator that lets a function run at most limit times."""
    count = 0

    def callLimiter(function):
        """Wrap function so that it is blocked above the call limit."""
        def limit_function(*args: Any, **kwds: Any):
            """Call function if the limit is not reached, else print
            an error."""
            nonlocal count
            if count >= limit:
                print(f"Error: {function} called too many times")
                return None
            count += 1
            return function(*args, **kwds)
        return limit_function
    return callLimiter
