from load_image import ft_load
import matplotlib.pyplot as plt
import numpy as np


def main():
    """
    Load an image, print information about it, zoom into a region,
    and display both the original and zoomed versions.
    """
    try:
        # Load the image
        img = ft_load("animal.jpeg")

        if img is None:
            return

        # Print image information
        print(f"The shape of image is: {img.shape}")
        print(img)

        # Zoom/slice the image (400x400 pixel region starting at [100:500, 450:850])
        # This creates a zoomed version
        zoomed = img[100:500, 450:850]

        # Print the shape after slicing
        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)

        # Display the original and zoomed images side by side
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

        # Convert images to uint8 for proper display (if needed)
        ax1.imshow(img.astype(np.uint8))
        ax1.set_title("Original Image")
        ax1.set_xlabel("X axis")
        ax1.set_ylabel("Y axis")

        ax2.imshow(zoomed.astype(np.uint8))
        ax2.set_title("Zoomed Region (100:500, 450:850) , 400x400")
        ax2.set_xlabel("X axis")
        ax2.set_ylabel("Y axis")

        # plt.tight_layout()
        arr = np.array([0, 1 ,2])
        plt.plot(arr)
        plt.show()

    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()
