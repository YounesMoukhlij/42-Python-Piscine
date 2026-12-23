import sys


def count_chars(text: str) -> None:
    """Print the number of each kind of character found in text."""
    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    print(f"The text contains {len(text)} characters:")
    print(f"{sum(1 for c in text if c.isupper())} upper letters")
    print(f"{sum(1 for c in text if c.islower())} lower letters")
    print(f"{sum(1 for c in text if c in punctuation)} punctuation marks")
    print(f"{sum(1 for c in text if c.isspace())} spaces")
    print(f"{sum(1 for c in text if c.isdigit())} digits")


def main() -> None:
    """Count the characters of the argument, or of a prompted text."""
    try:
        if len(sys.argv) > 2:
            raise AssertionError("more than one argument is provided")
        if len(sys.argv) == 2 and sys.argv[1] != "":
            text = sys.argv[1]
        else:
            print("What is the text to count?")
            text = sys.stdin.readline()
        count_chars(text)
    except AssertionError as error:
        print(f"AssertionError: {error}")
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
