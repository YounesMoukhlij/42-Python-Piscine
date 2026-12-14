import matplotlib.pyplot as plt
from load_csv import load


def main():
    # Load the population data
    df = load("population_total.csv")
    if df is None:
        return
    # Get Belgium and France rows
    belgium = df[df['country'] == 'Belgium']
    france = df[df['country'] == 'France']
    if belgium.empty or france.empty:
        print("Error: Could not find data for both countries")
        return
    # Extract years (columns 1 to 251 for 1800-2050)
    # Get all year columns (they are string column names from 1800 to 2100)
    year_cols = [col for col in df.columns if col != 'country']
    # Filter for years 1800-2050
    years = [int(y) for y in year_cols if 1800 <= int(y) <= 2050]
    years = sorted(years)
    # Extract population data for Belgium and France
    belgium_row = belgium.iloc[0]
    france_row = france.iloc[0]
    belgium_pop = [belgium_row[str(y)] for y in years]
    france_pop = [france_row[str(y)] for y in years]

    # Convert population values ('B', 'M', 'k' suffixes) to numbers
    def convert_population(pop_str):
        if isinstance(pop_str, (int, float)):
            return pop_str
        pop_str = str(pop_str).strip()
        if 'B' in pop_str:
            return float(pop_str.replace('B', '')) * 1e9
        elif 'M' in pop_str:
            return float(pop_str.replace('M', '')) * 1e6
        elif 'k' in pop_str:
            return float(pop_str.replace('k', '')) * 1e3
        else:
            return float(pop_str)

    belgium_pop = [convert_population(p) for p in belgium_pop]
    france_pop = [convert_population(p) for p in france_pop]
    # Create the plot
    plt.figure(figsize=(12, 6))
    plt.plot(years, belgium_pop, label='Belgium', linewidth=2,
             color='steelblue')
    plt.plot(years, france_pop, label='France', linewidth=2,
             color='darkgreen')
    # Add title and labels
    plt.title('Population Projections', fontsize=14, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Population', fontsize=12)
    # Add legend
    plt.legend(loc='upper left', fontsize=11)
    # Format y-axis to show values in millions
    ax = plt.gca()
    ax.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f'{int(x/1e6)}M'))
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
