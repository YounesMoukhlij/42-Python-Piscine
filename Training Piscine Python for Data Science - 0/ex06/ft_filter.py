

def isEven(n):
    if n % 2 == 0:
        return True
    else:
        return False




def ft_filter(function_to_apply, iterable):
    """
    filter(function or None, iterable) --> filter object

    Return an iterator yielding those items of iterable for which function(item)
    is true. If function is None, return the items that are true.
    """

    newlist = []
    # print(iterable)
    if function_to_apply :
        for item in iterable:

            if function_to_apply(item) is True:
                newlist.append(item)

    return newlist


if __name__ == "__main__":

    lisst = [1, 2, 3 ,4 ,5]
    received = ft_filter(isEven, lisst)
    # print(ft_filter.__doc__)
    print(received)
