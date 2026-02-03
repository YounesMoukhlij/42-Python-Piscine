import sys
from ft_filter import ft_filter


def parse() -> list:
    """
    Validates arguments and returns the list of words if valid, else None.
    Requirements:
    - 2 arguments.
    - arg 1: No special characters (only alnum + space).
    - arg 2: Integer.
    """
    # Check number of arguments
    if len(sys.argv) != 3:
        return None

    S = sys.argv[1]

    # Check for illegal characters using list comprehension
    for c in S:
        if not c.isalnum() and not c.isspace():
            return None


    if not int(sys.argv[2]) :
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

    
    # Use ft_filter with lambda and list comprehension
    storedlist = ft_filter(lambda v: len(v) > N, splitedSentence)

    return storedlist


# just to practice and learn
# def main() -> list:

#     print("das")
#     # print(sys.argv)
#     # print(len(sys.argv))
#     # print(sys.argv[0])
#     # print(sys.argv[1])
#     # print(sys.argv[2])


#     storedlist = []
#     splitedSentence = sys.argv[1].split(' ')


#     if len(sys.argv) != 3:
#         print("AssertionError: the arguments are bad")
#     for item  in splitedSentence:

#         if len(item) > int(sys.argv[2]):
#             storedlist.append(item)

#     return storedlist




if __name__ == "__main__":
    result = main()
    if result is not None:
        print(result)

