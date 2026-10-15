import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """
    Load a CSV file and return a dataset with its dimensions.
    Returns None if the path is bad or format is invalid.
    """

    try:
        data = pd.read_csv(path)
        print(f"Loading dataset of dimensions {data.shape}")
        return data
    except FileNotFoundError:
        print(f"Error: File '{path}' not found")
        return None
    except pd.errors.ParserError:
        print(f"Error: File '{path}' has an invalid format")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None
