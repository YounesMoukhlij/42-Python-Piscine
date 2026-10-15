
# def isEven(n):
#     if n % 2 == 0:
#         return True
#     else:
#         return False


def ft_filter(function_to_apply, iterable):
    """Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""

    for item in iterable:
        if function_to_apply is None:
            if item:
                yield item
        elif function_to_apply(item):
            yield item


# def main() -> None:
#     print(filter.__doc__)
#     print(ft_filter.__doc__)

#     new_list = [1, 2, 3, 4, 5]

#     received = ft_filter(isEven, new_list)
#     expected = filter(isEven, new_list)

#     print(list(received))
#     print(list(expected))


# if __name__ == "__main__":
#     main()
