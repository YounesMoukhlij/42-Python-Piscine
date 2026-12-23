import matplotlib.pyplot as plt
from load_csv import load


def main() -> None:
    """Display life expectancy against GDP per person in 1900
    for every country."""
    try:
        life = load("life_expectancy_years.csv")
        income = load(
            "income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
        if life is None or income is None:
            return
        year = "1900"
        merged = life[["country", year]].merge(
            income[["country", year]], on="country",
            suffixes=("_life", "_income")).dropna()
        plt.scatter(merged[f"{year}_income"], merged[f"{year}_life"],
                    label="Countries")
        plt.xscale("log")
        plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
        plt.title(year)
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.legend()
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
