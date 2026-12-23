import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from load_csv import load


def to_number(value) -> float:
    """Convert a population value such as '33.5M', '850k' or '1.2B'
    into a number."""
    if not isinstance(value, str):
        return float(value)
    units = {"k": 1e3, "M": 1e6, "B": 1e9}
    if value[-1] in units:
        return float(value[:-1]) * units[value[-1]]
    return float(value)


def main() -> None:
    """Compare the population of Morocco and France from 1800 to 2050."""
    try:
        data = load("population_total.csv")
        if data is None:
            return
        years = [y for y in data.columns[1:] if 1800 <= int(y) <= 2050]
        for country in ("Morocco", "France"):
            row = data[data["country"] == country]
            if row.empty:
                print(f"Error: {country} not found in the dataset")
                return
            population = [to_number(v) for v in row.iloc[0][years]]
            plt.plot([int(y) for y in years], population, label=country)
        plt.gca().yaxis.set_major_formatter(
            FuncFormatter(lambda value, _: f"{value / 1e6:.0f}M"))
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.legend(loc="lower right")
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
