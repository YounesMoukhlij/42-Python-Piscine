import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a CSV dataset, print its dimensions and return it.

    Return None (after printing an error) if the path or format is bad.
    """
    try:
        if not isinstance(path, str) or not path.lower().endswith(".csv"):
            raise ValueError("the file must be a .csv file")
        data = pd.read_csv(path)
        print(f"Loading dataset of dimensions {data.shape}")
        return data
    except FileNotFoundError:
        print(f"Error: file '{path}' not found")
    except pd.errors.EmptyDataError:
        print(f"Error: file '{path}' is empty")
    except pd.errors.ParserError:
        print(f"Error: file '{path}' has an invalid format")
    except Exception as error:
        print(f"Error: {error}")
    return None
