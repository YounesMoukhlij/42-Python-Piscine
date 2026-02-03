from load_image import ft_load
import matplotlib.pyplot as plt
import numpy as np


def main():
    """
    Load an image, cut a square part from it, transpose it,
    and display the result.
    """
    try:
        # Load the image
        img = ft_load("animal.jpeg")

        if img is None:
            return

        # Cut a square part from the image (400x400 from [100:500, 450:850])
        cut_img = img[100:500, 450:850]

        # Print the shape before transpose
        print(f"The shape of image is: {cut_img.shape}")
        print(cut_img)

        # Transpose the image manually (swap rows and columns)
        # Create a new array with swapped dimensions
        height, width, channels = cut_img.shape
        transposed = np.zeros((width, height, channels), dtype=cut_img.dtype)

        # Manually swap rows and columns
        for i in range(height):
            for j in range(width):
                for c in range(channels):
                    transposed[j, i, c] = cut_img[i, j, c]

        # Print the shape after transpose
        print(f"New shape after transpose: {transposed.shape}")
        print(transposed)

        # Display the original and transposed images side by side
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

        # Original image
        ax1.imshow(cut_img.astype(np.uint8))
        ax1.set_title("Original Image")
        ax1.set_xlabel("X axis")
        ax1.set_ylabel("Y axis")

        # Transposed image
        ax2.imshow(transposed.astype(np.uint8))
        ax2.set_title("Transposed Image")
        ax2.set_xlabel("X axis")
        ax2.set_ylabel("Y axis")

        plt.tight_layout()
        plt.show()

    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()
