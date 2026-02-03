from PIL import Image
import numpy as np


def ft_load(path: str):
    """
    Load an image, print its format and shape, and return it as a numpy array.

    Args:
        path: Path to the image file (JPG/JPEG)

    Returns:
        A numpy array representing the image in RGB format
    """
    try:
        # Check if file exists and has valid extension
        if not path.lower().endswith(('.jpg', '.jpeg')):
            raise ValueError("Error: Only JPG/JPEG formats are supported")
        # Open the image
        img = Image.open(path)
        # Convert to RGB if necessary (in case it's RGBA or grayscale)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        # Convert to numpy array
        img_array = np.array(img)
        # Print format and shape
        print(f"The shape of image is: {img_array.shape}")
        return img_array
    except FileNotFoundError:
        print(f"Error: File '{path}' not found")
        # return None
    except ValueError as e:
        print(e)
        # return None
    except Exception as e:
        print(f"Error: {str(e)}")
        # return None
