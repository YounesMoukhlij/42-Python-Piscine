import sys


def parse() -> list:
    """
    Validates arguments and returns the list of words if valid, else None.
    Requirements:
    - 2 arguments.
    - arg 1: No special characters (only alnum + space).
    - arg 2: Integer.
    """
    # Check number of arguments
    if len(sys.argv) != 2:
        return None

    S = sys.argv[1]

    # Check for illegal characters using list comprehension
    for c in S:
        if not c.isalnum() and not c.isspace():
            return None
    return S


def main():
    """
    Main function to execute the Morse code encoder.
    It validates the input arguments and prints the Morse code representation
    of the provided string.
    """
    result = parse()
    if result is None:
        print("AssertionError: the arguments are bad")
        return None
    morceShifra = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
        'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
        'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
        'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
        'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
        'Z': '--..',
        '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
        '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
        ' ': '/',
        'a': '.-', 'b': '-...', 'c': '-.-.', 'd': '-..', 'e': '.',
        'f': '..-.', 'g': '--.', 'h': '....', 'i': '..', 'j': '.---',
        'k': '-.-', 'l': '.-..', 'm': '--', 'n': '-.', 'o': '---',
        'p': '.--.', 'q': '--.-', 'r': '.-.', 's': '...', 't': '-',
        'u': '..-', 'v': '...-', 'w': '.--', 'x': '-..-', 'y': '-.--',
        'z': '--..',
    }
    valid = len(result) - 1
    for i in range(len(result)):
        if result[i] in morceShifra:
            print(morceShifra[result[i]], end="")
        else:
            print(result[i], end="")
        if i == valid:
            continue
        else:
            print(" ", end="")
    print()


if __name__ == "__main__":
    main()
