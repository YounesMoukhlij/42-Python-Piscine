from load_csv import load
import matplotlib.pyplot as plt


def main():
    # Load the data
    data = load("../ex00/life_expectancy_years.csv")
    if data is None:
        print("Failed to load data")
        return
    # Get Morocco's data
    morocco_data = data[data['country'] == 'Morocco']
    if morocco_data.empty:
        print("Morocco not found in the dataset")
        return
    # Extract year columns (all columns except 'country')
    years = [int(col) for col in data.columns if col != 'country']
    life_expe = morocco_data.iloc[0, 1:].values
    # Create the plot
    plt.figure(figsize=(12, 6))
    plt.plot(years, life_expe, linewidth=2, color='blue', label='Morocco')
    # Add title and labels
    plt.title('Morocco Life expectancy Projections', fontsize=14)
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Life expectancy', fontsize=12)
    # Add legend
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
