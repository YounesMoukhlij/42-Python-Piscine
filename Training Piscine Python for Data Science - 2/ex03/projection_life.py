import pandas as pd
import matplotlib.pyplot as plt
from load_csv import load


def main():
    # Load both datasets
    life_expectancy_df = load("life_expectancy_years.csv")
    gdp_df = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")

    if life_expectancy_df is None or gdp_df is None:
        return

    # Year to display
    year = "1900"

    # Extract data for year 1900
    countries = life_expectancy_df['country']
    life_expectancy = life_expectancy_df[year]
    gdp = gdp_df[year]

    # Create a dataframe with the data for 1900
    data_1900 = pd.DataFrame({
        'country': countries,
        'life_expectancy': life_expectancy,
        'gdp': gdp
    })

    # Remove NaN values
    data_1900 = data_1900.dropna()

    # Create scatter plot
    plt.figure(figsize=(12, 6))
    plt.scatter(data_1900['gdp'], data_1900['life_expectancy'],
                alpha=0.6, s=100, color='steelblue')

    # Add title and labels
    plt.title(year, fontsize=16, fontweight='bold')
    plt.xlabel('Gross domestic product', fontsize=12)
    plt.ylabel('Life Expectancy', fontsize=12)

    # Add grid
    plt.grid(True, alpha=0.3)

    # Use log scale for x-axis since GDP values have a wide range
    plt.xscale('log')

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
