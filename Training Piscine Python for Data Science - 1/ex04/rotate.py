import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def transpose(matrix: list) -> list:
    """Return the transpose of a 2D list, without any library."""
    return [[matrix[row][col] for row in range(len(matrix))]
            for col in range(len(matrix[0]))]


def main() -> None:
    """Cut a 400x400 square of one channel out of animal.jpeg,
    transpose it by hand, print it and display it."""
    try:
        image = ft_load("animal.jpeg")
        if image is None:
            return
        square = image[100:500, 450:850, 0:1]
        print(f"The shape of image is: {square.shape} "
              f"or {square.shape[:2]}")
        print(square)
        flat = [[pixel[0] for pixel in row] for row in square.tolist()]
        rotated = np.array(transpose(flat), dtype=np.uint8)
        print(f"New shape after Transpose: {rotated.shape}")
        print(rotated)
        plt.imshow(rotated, cmap="gray")
        plt.title("Transposed image")
        plt.xlabel("X (pixels)")
        plt.ylabel("Y (pixels)")
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
