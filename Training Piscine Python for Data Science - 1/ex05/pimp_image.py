import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def ft_invert(array: np.array) -> np.array:
    """
    Inverts the color of an image (negative effect).
    Uses: =, +, -
    """
    inverted = array.copy()
    inverted = 255 - inverted
    print(inverted)
    return inverted


def ft_red(array: np.array) -> np.array:
    """
    Applies a red filter to an image (removes green and blue channels).
    Uses: =
    """
    red_filter = array.copy()
    red_filter[:, :, 1] = 0  # Remove green
    red_filter[:, :, 2] = 0  # Remove blue
    print(red_filter)
    return red_filter


def ft_green(array: np.array) -> np.array:
    """
    Applies a green filter to an image (removes red and blue channels).
    Uses: -
    """
    green_filter = array.copy()
    green_filter[:, :, 0] = green_filter[:, :, 0] - green_filter[:, :, 0]  # Remove red
    green_filter[:, :, 2] = green_filter[:, :, 2] - green_filter[:, :, 2]  # Remove blue
    print(green_filter)
    return green_filter


def ft_blue(array: np.array) -> np.array:
    """
    Applies a blue filter to an image (removes red and green channels).
    Uses: =
    """
    blue_filter = array.copy()
    blue_filter[:, :, 0] = 0  # Remove red
    blue_filter[:, :, 1] = 0  # Remove green
    print(blue_filter)
    return blue_filter


def ft_grey(array: np.array) -> np.array:
    """
    Converts the image to grayscale.
    Uses: =, /
    """
    grey = array.copy()
    # Convert to grayscale using average of RGB channels
    grey_values = (grey[:, :, 0].astype(np.float32) +
                   grey[:, :, 1].astype(np.float32) +
                   grey[:, :, 2].astype(np.float32)) / 3
    grey[:, :, 0] = grey_values.astype(np.uint8)
    grey[:, :, 1] = grey_values.astype(np.uint8)
    grey[:, :, 2] = grey_values.astype(np.uint8)
    print(grey)
    return grey


def main():
    """
    Load image and display all 5 color filters.
    """
    try:
        # Load the image
        array = ft_load("landscape.jpg")

        if array is None:
            return

        # Apply all filters
        inverted = ft_invert(array)
        red = ft_red(array)
        green = ft_green(array)
        blue = ft_blue(array)
        grey = ft_grey(array)

        # Display all images in a grid
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))

        # Original image
        axes[0, 0].imshow(array.astype(np.uint8))
        axes[0, 0].set_title("Original")
        axes[0, 0].axis('off')

        # Invert
        axes[0, 1].imshow(inverted.astype(np.uint8))
        axes[0, 1].set_title("Invert")
        axes[0, 1].axis('off')

        # Red
        axes[0, 2].imshow(red.astype(np.uint8))
        axes[0, 2].set_title("Red")
        axes[0, 2].axis('off')

        # Green
        axes[1, 0].imshow(green.astype(np.uint8))
        axes[1, 0].set_title("Green")
        axes[1, 0].axis('off')

        # Blue
        axes[1, 1].imshow(blue.astype(np.uint8))
        axes[1, 1].set_title("Blue")
        axes[1, 1].axis('off')

        # Grey
        axes[1, 2].imshow(grey.astype(np.uint8))
        axes[1, 2].set_title("Grey")
        axes[1, 2].axis('off')

        plt.tight_layout()
        plt.show()

    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()
