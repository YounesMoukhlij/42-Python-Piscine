import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D array, slice its rows from start to end,
    print the new shape and return the sliced array as a list.

    Return None (after printing an error) if the input is invalid.
    """
    try:
        if not isinstance(family, list) or len(family) == 0:
            raise TypeError("family must be a non-empty list")
        if not all(isinstance(row, list) for row in family):
            raise TypeError("family must be a list of lists")
        if any(len(row) != len(family[0]) for row in family):
            raise ValueError("all rows of family must have the same size")
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("start and end must be integers")
        array = np.array(family)
        print(f"My shape is : {array.shape}")
        sliced = array[start:end]
        print(f"My new shape is : {sliced.shape}")
        return sliced.tolist()
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return None
