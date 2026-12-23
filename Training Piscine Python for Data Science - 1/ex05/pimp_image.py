import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def show(array: np.ndarray, title: str) -> None:
    """Display an image with a title."""
    plt.imshow(array)
    plt.title(title)
    plt.axis("off")
    plt.show()


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Inverts the color of the image received."""
    result = 255 - array
    show(result, "Invert")
    return result


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keeps only the red channel of the image received."""
    result = array * np.array([1, 0, 0], dtype=np.uint8)
    show(result, "Red")
    return result


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keeps only the green channel of the image received."""
    result = array.copy()
    result[:, :, 0] = result[:, :, 0] - result[:, :, 0]
    result[:, :, 2] = result[:, :, 2] - result[:, :, 2]
    show(result, "Green")
    return result


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keeps only the blue channel of the image received."""
    result = array.copy()
    result[:, :, 0] = 0
    result[:, :, 1] = 0
    show(result, "Blue")
    return result


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Turns the image received into shades of grey."""
    result = array.copy()
    result[:, :, :] = np.sum(array, axis=2, keepdims=True, dtype=int) / 3
    show(result, "Grey")
    return result


def main() -> None:
    """Load landscape.jpg and display it through every filter."""
    try:
        array = ft_load("landscape.jpg")
        if array is None:
            return
        print(array)
        show(array, "Original")
        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)
        print(ft_invert.__doc__)
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
