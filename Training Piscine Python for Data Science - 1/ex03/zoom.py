import matplotlib.pyplot as plt
from load_image import ft_load


def main() -> None:
    """Load animal.jpeg, print its pixels, then zoom on a 400x400 area
    of one channel, print it and display it with its axis scale."""
    try:
        image = ft_load("animal.jpeg")
        if image is None:
            return
        print(image)
        zoomed = image[100:500, 450:850, 0:1]
        print(f"New shape after slicing: {zoomed.shape} "
              f"or {zoomed.shape[:2]}")
        print(zoomed)
        plt.imshow(zoomed, cmap="gray")
        plt.title("Zoomed image")
        plt.xlabel("X (pixels)")
        plt.ylabel("Y (pixels)")
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
