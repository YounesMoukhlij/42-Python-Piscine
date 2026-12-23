from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray | None:
    """Load a JPG/JPEG image, print its shape and return its RGB pixels.

    Return None (after printing an error) if the image cannot be loaded.
    """
    try:
        if not isinstance(path, str):
            raise TypeError("path must be a string")
        if not path.lower().endswith((".jpg", ".jpeg")):
            raise ValueError("only JPG and JPEG formats are supported")
        with Image.open(path) as img:
            array = np.array(img.convert("RGB"))
        print(f"The shape of image is: {array.shape}")
        return array
    except FileNotFoundError:
        print(f"Error: file '{path}' not found")
    except (TypeError, ValueError) as error:
        print(f"Error: {error}")
    except Exception as error:
        print(f"Error: cannot load '{path}': {error}")
    return None
