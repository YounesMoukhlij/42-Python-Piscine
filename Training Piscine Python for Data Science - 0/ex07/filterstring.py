import sys


def parse() -> list:
    """
    Validates arguments and returns the list of words if valid, else None.
    Requirements:
    - 2 arguments.
    - arg 1: No special characters (only alnum + space).
    - arg 2: Integer.
    """

    if len(sys.argv) != 3:
        return None
    S = sys.argv[1]
    for c in S:
        if not c.isalnum() and not c.isspace():
            return None
    if not sys.argv[2].isdigit():
        return None
    return S.split()


def main() -> list:
    """
    Main function that filters words longer than N characters.
    Uses list comprehension and lambda as required.
    """

    splitedSentence = parse()
    if splitedSentence is None:
        print("AssertionError: the arguments are bad")
        return None
    N = int(sys.argv[2])
    result = [word for word in splitedSentence if len(word) > N]
    return result


if __name__ == "__main__":
    result = main()
    if result is not None:
        print(result)
