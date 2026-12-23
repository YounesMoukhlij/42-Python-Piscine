import matplotlib.pyplot as plt
from load_csv import load


def main() -> None:
    """Display the life expectancy of Morocco over the years."""
    try:
        data = load("life_expectancy_years.csv")
        if data is None:
            return
        country = "Morocco"
        row = data[data["country"] == country]
        if row.empty:
            print(f"Error: {country} not found in the dataset")
            return
        years = [int(year) for year in data.columns[1:]]
        plt.plot(years, row.iloc[0, 1:].astype(float))
        plt.title(f"{country} Life expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life expectancy")
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
