import sys


def Count_Upper(string: str):
    """Count the number of upper-case letters in a string.

    Args:
        string: A string to analyze
    """
    counter = 0
    for x in string:
        if x.isupper():
            counter += 1
    print(f"{counter} upper letters")


def Count_Lower(string: str):
    """Count the number of lower-case letters in a string.

    Args:
        string: A string to analyze
    """
    counter = 0
    for x in string:
        if x.islower():
            counter += 1
    print(f"{counter} lower letters")


def Count_Specials(string: str):
    """Count punctuation marks and spaces in a string.

    Args:
        string: A string to analyze
    """
    space_counter = 0
    punctuation_counter = 0
    for x in string:
        if x == " " or x == "\n":
            space_counter += 1
        elif x.isdigit() is False and x.isalpha() is False:
            punctuation_counter += 1
    print(f"{punctuation_counter} punctuation marks")
    print(f"{space_counter} spaces")


def Count_digits(string: str):
    """Count the number of digits in a string.

    Args:
        string: A string to analyze
    """
    counter = 0
    for x in string:
        if x.isdigit():
            counter += 1
    print(f"{counter} digits")


def Count_Words(string):
    """Analyze text and count different character types.

    Args:
        string: A string to analyze

    Prints the total character count and breakdown by type.
    """
    print(f"The text contains {len(string)} characters:")
    Count_Upper(string)
    Count_Lower(string)
    Count_Specials(string)
    Count_digits(string)

    return


def filter_Data(argv) -> int:
    """Validate command-line arguments.

    Args:
        argv: Command-line arguments list

    Returns:
        0 if exactly one argument is provided, 1 otherwise
    """

    if len(argv) > 2:
        print("AssertionError: more than one argument is provided")
        return 1
    return 0


def main():
    """Main entry point of the program.

    Validates arguments and analyzes the provided text.
    """
    if filter_Data(sys.argv) == 0:
        if len(sys.argv) == 1:
            print("What is the text to count?")
            text = sys.stdin.read()
        elif len(sys.argv) == 2:
            text = sys.argv[1]
        else:
            return 1
        Count_Words(text)
    return


if __name__ == "__main__":
    main()
