def ft_statistics(*args, **kwargs) -> None:
    """
    Calculate statistics (mean, median, quartile, std, var) from a list of numbers

    Args:
        *args: Variable number of numeric values
        **kwargs: Keyword arguments where values specify which statistics to calculate
                 ('mean', 'median', 'quartile', 'std', 'var')
    """
    try:
        # Convert args to a sorted list
        data = sorted(list(args))

        # If no data, print ERROR for all requested statistics
        if not data:
            for key, value in kwargs.items():
                if value in ['mean', 'median', 'quartile', 'std', 'var']:
                    print("ERROR")
            return

        # Calculate statistics as needed
        for key, stat_name in kwargs.items():
            try:
                if stat_name == "mean":
                    mean = sum(data) / len(data)
                    print(f"Mean : {mean}")

                elif stat_name == "median":
                    n = len(data)
                    if n % 2 == 0:
                        median = (data[n // 2 - 1] + data[n // 2]) / 2
                    else:
                        median = data[n // 2]
                    print(f"Median : {median}")

                elif stat_name == "quartile":
                    n = len(data)
                    # 25th percentile (Q1) - using index method
                    q1_index = int(n * 0.25)
                    if q1_index >= len(data):
                        q1_index = len(data) - 1
                    q1 = float(data[q1_index])

                    # 75th percentile (Q3) - using index method
                    q3_index = int(n * 0.75)
                    if q3_index >= len(data):
                        q3_index = len(data) - 1
                    q3 = float(data[q3_index])

                    print(f"Quartile : [{q1}, {q3}]")

                elif stat_name == "std":
                    mean = sum(data) / len(data)
                    variance = sum((x - mean) ** 2 for x in data) / len(data)
                    std = variance ** 0.5
                    print(f"Std : {std}")

                elif stat_name == "var":
                    mean = sum(data) / len(data)
                    variance = sum((x - mean) ** 2 for x in data) / len(data)
                    print(f"Var : {variance}")

            except Exception:
                print("ERROR")

    except Exception:
        print("ERROR")


def main() -> None:
    ft_statistics()

if __name__ == "__main__":
    main()