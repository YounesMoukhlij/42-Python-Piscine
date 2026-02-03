import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """
    Takes a 2D array, prints its shape, and returns a truncated version.

    Args:
        family: A 2D list (array)
        start: Starting index for slicing
        end: Ending index for slicing

    Returns:
        A truncated version of the array using slicing

    Raises:
        TypeError: If family is not a list or elements are not lists
        ValueError: If inner lists have different sizes
    """
    try:
        # Check if family is a list
        if not isinstance(family, list):
            raise TypeError("Error: family must be a list")
        # Check if family is empty
        if len(family) == 0:
            raise ValueError("Error: family list cannot be empty")
        # Check if all elements are lists
        for item in family:
            if not isinstance(item, list):
                raise TypeError("Error: all elements in family must be lists")

        # Check if all inner lists have the same size
        first_length = len(family[0])
        for i, item in enumerate(family):
            if len(item) != first_length:
                raise ValueError("Error: The inner lists must have same size")
        # Convert to numpy array
        array = np.array(family)
        # Slice the array
        sliced = array[start:end]
        # Print shapes
        print("My shape is :", array.shape)
        print("My new shape is :", sliced.shape)

        # Convert back to list and return
        return sliced.tolist()

    except (TypeError, ValueError) as e:
        print(str(e))
        return None
