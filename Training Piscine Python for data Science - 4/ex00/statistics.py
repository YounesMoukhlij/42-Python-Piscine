from typing import Any


def mean(data: list) -> float:
    """Return the mean of a non-empty list of numbers."""
    return sum(data) / len(data)


def median(data: list) -> float:
    """Return the median of a non-empty sorted list of numbers."""
    middle = len(data) // 2
    if len(data) % 2:
        return data[middle]
    return (data[middle - 1] + data[middle]) / 2


def quartile(data: list) -> list:
    """Return the first and third quartiles of a non-empty sorted list."""
    return [float(data[len(data) // 4]), float(data[len(data) * 3 // 4])]


def var(data: list) -> float:
    """Return the variance of a non-empty list of numbers."""
    average = mean(data)
    return sum((x - average) ** 2 for x in data) / len(data)


def std(data: list) -> float:
    """Return the standard deviation of a non-empty list of numbers."""
    return var(data) ** 0.5


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Print the statistics named in kwargs (mean, median, quartile,
    std, var) of the numbers given in args. Print ERROR for each
    requested statistic that cannot be computed."""
    operations = {"mean": mean, "median": median, "quartile": quartile,
                  "std": std, "var": var}
    valid = all(isinstance(x, (int, float)) and not isinstance(x, bool)
                for x in args)
    data = sorted(args) if valid else []
    for name in kwargs.values():
        if name not in operations:
            continue
        if not data:
            print("ERROR")
        else:
            print(f"{name} : {operations[name](data)}")
