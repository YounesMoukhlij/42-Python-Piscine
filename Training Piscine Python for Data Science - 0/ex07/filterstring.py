import sys


def main() -> None:
    """Print the words of S that are longer than N characters."""
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")
        text = sys.argv[1]
        try:
            n = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")
        if not all(c.isalnum() or c == " " for c in text):
            raise AssertionError("the arguments are bad")
        words = [word for word in text.split(" ") if word]
        print(list(filter(lambda word: len(word) > n, words)))
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
